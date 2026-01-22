# Dify 插件市场提交指南

## 📦 准备工作清单

在提交之前，请确保：

- [x] 插件已打包成功: `shaoruidong-volcengine_ai_0.0.1.difypkg`
- [x] 所有作者名已改为: `shaoruidong`
- [x] 插件在本地测试通过
- [ ] 创建了自己的插件源码仓库
- [ ] 准备好插件市场配置文件

## 🚀 完整提交流程

### 步骤 1: 创建你的插件源码仓库

1. **在 GitHub 创建新仓库**
   - 仓库名: `dify-plugin-volcengine-ai`
   - 可见性: **Public（必须公开）**
   - 添加 README 和 LICENSE

2. **上传插件源码**
   ```bash
   # 在你的插件项目目录下
   git init
   git add .
   git commit -m "feat: Initial commit - Volcengine AI plugin for Dify"
   
   # 关联远程仓库（替换成你的实际地址）
   git remote add origin https://github.com/shaoruidong/dify-plugin-volcengine-ai.git
   git branch -M main
   git push -u origin main
   ```

3. **确保仓库包含必要文件**
   ```
   dify-plugin-volcengine-ai/
   ├── manifest.yaml          ✅ (author: shaoruidong)
   ├── README.md              ✅ 插件说明
   ├── PRIVACY.md             ✅ 隐私政策
   ├── LICENSE                ✅ 许可证（建议 MIT）
   ├── requirements.txt       ✅ Python 依赖
   ├── main.py                ✅ 入口文件
   ├── provider/              ✅ 提供者配置
   ├── tools/                 ✅ 工具实现
   ├── legacy/                ✅ SDK 代码
   └── _assets/               ✅ 图标和截图
       ├── icon_s_en.svg
       ├── v_1.png
       ├── v_2.png
       └── v_3.png
   ```

### 步骤 2: Fork Dify 插件市场仓库

1. **访问并 Fork**
   - 访问: https://github.com/langgenius/dify-plugins
   - 点击右上角 "Fork" 按钮
   - 等待 Fork 完成

2. **克隆你的 Fork**
   ```bash
   git clone https://github.com/shaoruidong/dify-plugins.git
   cd dify-plugins
   ```

3. **添加上游仓库（用于同步更新）**
   ```bash
   git remote add upstream https://github.com/langgenius/dify-plugins.git
   ```

### 步骤 3: 添加你的插件配置

1. **创建作者目录**
   ```bash
   mkdir -p plugins/shaoruidong
   ```

2. **创建插件配置文件**
   ```bash
   cd plugins/shaoruidong
   nano volcengine_ai.yaml  # 或使用其他编辑器
   ```

3. **填写配置内容**（参考 `dify_marketplace_submission.yaml`）
   ```yaml
   version: 0.0.1
   type: plugin
   author: shaoruidong
   name: volcengine_ai
   label:
     en_US: Volcengine AI
     zh_Hans: 火山引擎AI
     pt_BR: Volcengine AI
   description:
     en_US: Volcengine AI plugin provides powerful visual AI capabilities including text-to-image, image-to-image, text-to-video, and image-to-video generation powered by Jimeng AI.
     zh_Hans: 火山引擎AI插件提供强大的视觉AI能力，包括文生图、图生图、文生视频、图生视频等功能，由即梦AI驱动。
     pt_BR: O plugin Volcengine AI fornece poderosos recursos de IA visual.
   icon: icon_s_en.svg
   category: media
   verified: false
   repo: https://github.com/shaoruidong/dify-plugin-volcengine-ai
   created_at: 2025-01-22T00:00:00Z
   tags:
     en_US:
       - image-generation
       - video-generation
       - ai-art
       - volcengine
       - jimeng
     zh_Hans:
       - 图像生成
       - 视频生成
       - AI艺术
       - 火山引擎
       - 即梦AI
   screenshots:
     - _assets/v_1.png
     - _assets/v_2.png
     - _assets/v_3.png
   license: MIT
   ```

### 步骤 4: 提交 Pull Request

1. **提交更改**
   ```bash
   git add plugins/shaoruidong/volcengine_ai.yaml
   git commit -m "feat: Add Volcengine AI plugin by shaoruidong"
   ```

2. **推送到你的 Fork**
   ```bash
   git push origin main
   ```

3. **创建 Pull Request**
   - 访问你的 Fork: https://github.com/shaoruidong/dify-plugins
   - 点击 "Contribute" → "Open pull request"
   - 填写 PR 标题和描述

### 步骤 5: PR 描述模板

```markdown
## 插件信息

- **插件名称**: Volcengine AI (火山引擎AI)
- **作者**: shaoruidong
- **版本**: 0.0.1
- **类型**: Tool Plugin
- **分类**: Media

## 插件描述

火山引擎AI插件为 Dify 提供强大的视觉AI能力，包括：

### 功能列表
- ✅ 文生图 (Text-to-Image)
- ✅ 图生图 (Image-to-Image)
- ✅ 文生视频 (Text-to-Video)
- ✅ 图生视频 (Image-to-Video)
- ✅ 图像编辑 (Image Editing)

### 支持的模型
- 即梦AI-视频生成3.0 Pro
- 即梦AI-视频生成2.0
- 即梦AI-图像生成2.1
- 高美感通用3.0
- 人像写真
- 图像编辑3.0

## 测试状态

- [x] 本地测试通过
- [x] 文生视频功能正常
- [x] 图生视频功能正常
- [x] 所有工具配置正确
- [x] 参数验证完善

## 仓库链接

- 源码仓库: https://github.com/shaoruidong/dify-plugin-volcengine-ai
- 文档: 包含完整的 README 和使用说明

## 截图

（在 PR 中添加插件使用截图）

## Checklist

- [x] 插件配置文件格式正确
- [x] 所有必需字段已填写
- [x] 仓库是公开的
- [x] 包含 README.md
- [x] 包含 PRIVACY.md
- [x] 包含 LICENSE
- [x] author 字段与仓库 owner 一致
- [x] 插件已在本地测试通过
```

## 📝 重要注意事项

### 1. 仓库要求
- ✅ 必须是 **public（公开）** 仓库
- ✅ 仓库 owner 必须和 `author` 字段一致（都是 `shaoruidong`）
- ✅ 必须包含完整的源代码，不能只有 `.difypkg` 文件

### 2. 配置文件要求
- ✅ `manifest.yaml` 中的 `author` 必须是 `shaoruidong`
- ✅ 所有工具的 YAML 配置中的 `author` 也必须是 `shaoruidong`
- ✅ `created_at` 必须是 RFC3339 格式，且不能晚于当前时间

### 3. 文档要求
- ✅ `README.md`: 详细的插件说明和使用指南
- ✅ `PRIVACY.md`: 隐私政策（说明数据如何处理）
- ✅ `LICENSE`: 开源许可证（建议 MIT）

### 4. 图标和截图
- ✅ 图标: `_assets/icon_s_en.svg`（SVG 格式）
- ✅ 截图: 至少 1-3 张使用截图，展示插件功能

## 🔍 审核流程

1. **提交 PR** → Dify 团队会收到通知
2. **自动检查** → CI 会验证配置文件格式
3. **人工审核** → Dify 团队审核插件质量和安全性
4. **反馈修改** → 如有问题，会在 PR 中评论
5. **合并发布** → 审核通过后合并，插件上架市场

## ⏱️ 预计时间

- 提交 PR: 10-30 分钟
- 审核时间: 1-7 个工作日（取决于 Dify 团队的工作量）

## 🆘 常见问题

### Q1: 我的插件仓库必须叫什么名字？
A: 没有强制要求，但建议使用清晰的命名，如 `dify-plugin-volcengine-ai`

### Q2: 我可以提交私有仓库吗？
A: 不可以，插件仓库必须是公开的（public）

### Q3: 如果审核不通过怎么办？
A: Dify 团队会在 PR 中说明原因，你可以修改后重新提交

### Q4: 插件上架后可以更新吗？
A: 可以，更新 `manifest.yaml` 中的版本号，然后提交新的 PR

### Q5: 需要付费吗？
A: 提交到插件市场是免费的，但使用火山引擎 API 需要付费

## 📚 参考资源

- [Dify 插件开发文档](https://docs.dify.ai/plugins)
- [Dify 插件市场仓库](https://github.com/langgenius/dify-plugins)
- [插件示例](https://github.com/langgenius/dify-plugins/tree/main/plugins)

## ✅ 下一步行动

1. [ ] 创建插件源码仓库: `https://github.com/shaoruidong/dify-plugin-volcengine-ai`
2. [ ] 上传所有源代码到仓库
3. [ ] Fork `langgenius/dify-plugins`
4. [ ] 添加插件配置文件
5. [ ] 提交 Pull Request
6. [ ] 等待审核

---

**祝你提交顺利！如有问题，可以在 Dify 社区或 GitHub Issues 中寻求帮助。** 🎉
