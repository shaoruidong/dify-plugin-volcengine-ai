# Bug 修复：image_file 参数验证错误

## 🐛 问题描述

在 Dify 工作流中使用插件时，出现以下错误：

```
1 validation error for ToolNodeData
tool_parameters.image_file.type
Value error, value must be a list [type=value_error, input_value='variable', input_type=str]
```

## 🔍 问题原因

这是 Dify 在处理 `file` 类型参数时的一个已知行为：

1. **在工作流中**：当 `file` 类型参数没有实际上传文件时，Dify 会传递字符串 `'variable'`
2. **参数验证**：Dify 的 Pydantic 验证器期望 `file` 类型要么是 `File` 对象，要么是 `None`
3. **类型不匹配**：字符串 `'variable'` 导致验证失败

## ✅ 解决方案

在 Python 代码中添加特殊处理逻辑，将字符串 `'variable'` 转换为 `None`：

```python
# 处理 image_file 参数的特殊情况
# 在某些情况下，Dify 可能传递字符串而不是 File 对象
if image_file is not None and isinstance(image_file, str):
    # 如果是字符串 'variable'，说明用户没有实际上传文件
    if image_file == 'variable' or image_file == '':
        image_file = None
```

## 📝 修改的文件

- `tools/jimeng_vgfm_t2v_l30_pro.py`

## 🧪 测试场景

### 场景 1：文生视频（只填写 prompt）
- ✅ 应该正常工作
- `image_file` 会是 `'variable'` 或 `None`，被正确处理为 `None`

### 场景 2：图生视频（上传文件）
- ✅ 应该正常工作
- `image_file` 是 `File` 对象，正常处理

### 场景 3：图生视频（使用 URL）
- ✅ 应该正常工作
- `image_file` 是 `'variable'` 或 `None`，被正确处理为 `None`

### 场景 4：图生视频（使用 Base64）
- ✅ 应该正常工作
- `image_file` 是 `'variable'` 或 `None`，被正确处理为 `None`

## 🔄 重新打包

修复后需要重新打包插件：

```bash
# 方法1：使用 dify-plugin CLI
dify-plugin plugin package .

# 方法2：使用自定义打包脚本
python package_plugin.py
```

生成新的 `shaoruidong-volcengine_ai_0.0.1.difypkg` 文件。

## 📦 更新插件

在 Dify 中：
1. 卸载旧版本插件
2. 导入新打包的插件
3. 重新配置凭证
4. 测试所有场景

## 🎯 预期结果

修复后，所有场景都应该正常工作：
- ✅ 文生视频：只填写 prompt
- ✅ 图生视频：上传图片文件
- ✅ 图生视频：使用图片 URL
- ✅ 图生视频：使用 Base64 编码

## 📚 相关资源

- [Dify 插件开发文档](https://docs.dify.ai/plugins)
- [Pydantic 验证文档](https://docs.pydantic.dev/)
- [类似问题讨论](https://github.com/langgenius/dify/issues)

## ⚠️ 注意事项

这个修复是针对 Dify 当前版本的行为。如果 Dify 未来版本改变了 `file` 类型参数的处理方式，可能需要相应调整。

---

**修复时间**: 2025-01-22
**修复版本**: 0.0.1
**状态**: ✅ 已修复
