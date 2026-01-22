#!/usr/bin/env python3
"""
Dify Plugin Packaging Script
手动打包 Dify 插件为 .difypkg 文件
支持签名验证选项
"""

import os
import sys
import json
import zipfile
import yaml
import hashlib
from pathlib import Path

def package_plugin(root_dir=".", include_verification=None, verification_mode="none"):
    """
    打包插件为 .difypkg 文件
    
    Args:
        root_dir: 插件根目录
        include_verification: 是否包含验证文件 (None=自动选择, True/False=手动指定)
        verification_mode: 验证模式
            - "none": 不包含验证文件（推荐用于分享）
            - "community": 仅包含类别声明（需要Dify允许社区插件）
            - "hash": 包含插件哈希（需要Dify允许社区插件）
            - "original": 使用现有的验证文件
    """
    
    root_path = Path(root_dir).resolve()
    
    # 读取 manifest.yaml 获取插件信息
    manifest_path = root_path / "manifest.yaml"
    if not manifest_path.exists():
        print(f"错误: 找不到 manifest.yaml 文件在 {root_path}")
        return False
    
    with open(manifest_path, 'r', encoding='utf-8') as f:
        manifest = yaml.safe_load(f)
    
    plugin_name = manifest.get('name', 'plugin')
    version = manifest.get('version', '0.0.1')
    
    # 输出文件名
    output_filename = f"{plugin_name}_{version}.difypkg"
    output_path = root_path / output_filename
    
    # 处理验证文件
    verification_path = root_path / ".verification.dify.json"
    should_include_verification = False
    verification_content = None
    
    if include_verification is None:
        # 自动选择：如果存在验证文件，询问用户
        if verification_path.exists():
            print("\n⚠️  检测到 .verification.dify.json 文件")
            print("签名验证说明：")
            print("  - 如果 Dify 启用了签名验证，需要有效的签名才能安装")
            print("  - 对于分享给其他人的插件，建议不包含验证文件")
            print("  - 或者让用户在他们的 Dify 实例上禁用验证")
            print()
            choice = input("是否包含验证文件？(y/n) [默认: n]: ").strip().lower()
            should_include_verification = choice == 'y'
        else:
            should_include_verification = False
    else:
        should_include_verification = include_verification
    
    # 如果需要包含验证文件，根据模式生成内容
    if should_include_verification:
        if verification_mode == "original" and verification_path.exists():
            # 使用现有的验证文件
            with open(verification_path, 'r', encoding='utf-8') as f:
                verification_content = json.load(f)
        elif verification_mode == "community":
            # 仅类别声明
            verification_content = {
                "authorized_category": "community"
            }
        elif verification_mode == "hash":
            # 包含插件哈希（需要先打包才能计算，这里先创建占位符）
            verification_content = {
                "authorized_category": "community",
                "plugin_hash": "待计算",
                "hash_algorithm": "sha256"
            }
        else:
            # none 模式，不包含
            should_include_verification = False
    
    # 需要排除的文件和目录
    exclude_patterns = {
        '.git', '.gitignore', '__pycache__', '*.pyc', '*.pyo', 
         '.env.example', '.vscode', '.idea',
        '*.difypkg', 'package_plugin.py', 'LEARNING_DOC.md',
    }
    
    # 如果不包含验证文件，排除它
    if not should_include_verification:
        exclude_patterns.add('.verification.dify.json')
    
    def should_exclude(file_path):
        """判断文件是否应该被排除"""
        path_str = str(file_path)
        for pattern in exclude_patterns:
            if pattern.startswith('*'):
                if path_str.endswith(pattern[1:]):
                    return True
            elif pattern in path_str:
                return True
        return False
    
    # 创建 zip 文件
    print(f"\n{'='*60}")
    print(f"开始打包插件: {plugin_name} v{version}")
    print(f"输出文件: {output_filename}")
    if should_include_verification:
        print(f"验证模式: {verification_mode}")
    else:
        print(f"验证文件: 不包含（推荐用于分享）")
    print(f"{'='*60}\n")
    
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        file_count = 0
        
        # 先添加所有普通文件
        for file_path in root_path.rglob('*'):
            if file_path.is_file() and not should_exclude(file_path):
                # 计算相对路径
                arcname = file_path.relative_to(root_path)
                
                # 跳过输出文件本身
                if file_path == output_path:
                    continue
                
                print(f"  添加: {arcname}")
                zipf.write(file_path, arcname)
                file_count += 1
        
        # 如果需要包含验证文件，添加它
        if should_include_verification and verification_content:
            # 如果是 hash 模式，需要计算插件哈希（不包括验证文件本身）
            if verification_mode == "hash" and verification_content.get("plugin_hash") == "待计算":
                print("  计算插件哈希（不包括验证文件）...")
                # 先关闭zip文件，计算哈希（不包括验证文件）
                zipf.close()
                sha256_hash = hashlib.sha256()
                with zipfile.ZipFile(output_path, 'r') as temp_zip:
                    for item in temp_zip.infolist():
                        if item.filename != ".verification.dify.json":
                            sha256_hash.update(item.filename.encode('utf-8'))
                            sha256_hash.update(temp_zip.read(item.filename))
                plugin_hash = sha256_hash.hexdigest()
                verification_content["plugin_hash"] = plugin_hash
                # 重新打开zip文件添加验证文件
                zipf = zipfile.ZipFile(output_path, 'a', zipfile.ZIP_DEFLATED)
            
            # 将验证内容写入zip
            verification_json = json.dumps(verification_content, indent=2, ensure_ascii=False)
            zipf.writestr(".verification.dify.json", verification_json.encode('utf-8'))
            print(f"  添加: .verification.dify.json")
            file_count += 1
    
    file_size = output_path.stat().st_size / 1024  # KB
    print(f"\n{'='*60}")
    print(f"✅ 打包完成!")
    print(f"{'='*60}")
    print(f"   文件数量: {file_count}")
    print(f"   文件大小: {file_size:.2f} KB")
    print(f"   输出路径: {output_path}")
    
    # 提供使用说明
    print(f"\n{'='*60}")
    print("📦 使用说明")
    print(f"{'='*60}")
    
    if should_include_verification:
        print("\n⚠️  注意：此插件包含验证文件")
        print("如果导入时出现签名验证错误，请尝试：")
        print("  1. 在 Dify 服务器上禁用验证（推荐）：")
        print("     编辑 docker/.env 文件，添加：FORCE_VERIFYING_SIGNATURE=false")
        print("     然后重启：cd docker && docker compose down && docker compose up -d")
        print("  2. 或者联系 Dify 管理员获取签名")
        print("  3. 或者使用调试模式（python -m main）")
    else:
        print("\n✅ 此插件不包含验证文件（推荐用于分享）")
        print("如果导入时出现签名验证错误，请在 Dify 服务器上禁用验证：")
        print()
        print("  📝 方法 1：编辑 docker/.env 文件（推荐）")
        print("     添加：FORCE_VERIFYING_SIGNATURE=false")
        print("     然后重启：cd docker && docker compose down && docker compose up -d")
        print()
        print("  📝 方法 2：编辑 docker-compose.yml")
        print("     在 api 服务的 environment 中添加：")
        print("     - FORCE_VERIFYING_SIGNATURE=false")
        print("     然后重启服务")
        print()
        print("  📝 方法 3：使用调试模式（开发测试）")
        print("     配置 .env 后运行：python -m main")
        print()
        print("  📝 方法 4：联系 Dify 管理员")
        print("     请求禁用验证或将插件加入白名单")
        print()
        print("  📖 详细说明请查看：Dify服务器禁用验证完整指南.md")
    
    print(f"\n现在可以将 {output_filename} 导入到 Dify 平台了!")
    print(f"{'='*60}\n")
    
    return True

if __name__ == "__main__":
    # 支持命令行参数
    include_verification = None
    verification_mode = "none"
    
    if len(sys.argv) > 1:
        if "--no-verification" in sys.argv or "-n" in sys.argv:
            include_verification = False
        elif "--with-verification" in sys.argv or "-v" in sys.argv:
            include_verification = True
        elif "--community" in sys.argv or "-c" in sys.argv:
            include_verification = True
            verification_mode = "community"
        elif "--hash" in sys.argv or "-h" in sys.argv:
            include_verification = True
            verification_mode = "hash"
        elif "--original" in sys.argv or "-o" in sys.argv:
            include_verification = True
            verification_mode = "original"
    
    package_plugin(include_verification=include_verification, verification_mode=verification_mode)
