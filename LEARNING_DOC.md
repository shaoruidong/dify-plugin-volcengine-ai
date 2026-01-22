# Dify 插件开发学习文档 - 即梦 AI 插件

## 项目概述

这是一个为 Dify 平台开发的即梦 AI（Volcengine）插件，提供多种 AI 视觉能力，包括文生图、图生图、文生视频等功能。

## 项目结构

```
.
├── manifest.yaml                 # 插件清单文件（核心配置）
├── requirements.txt              # Python 依赖
├── main.py                       # 插件入口文件
├── GUIDE.md                      # Dify 插件开发指南
├── README.md                     # 项目说明文档
├── PRIVACY.md                    # 隐私政策
├── provider/                     # 工具提供者配置
│   ├── volcengine_ai.py         # 提供者实现（凭证验证）
│   └── volcengine_ai.yaml       # 提供者配置（凭证定义、工具列表）
├── tools/                        # 具体工具实现
│   ├── high_aes_general_v30l_zt2i.py/yaml
│   ├── i2i_portrait_photo.py/yaml
│   ├── seededit_v30.py/yaml
│   ├── jimeng_high_aes_general_v21_L.py/yaml
│   ├── jimeng_vgfm_t2v_l20.py/yaml
│   ├── jimeng_vgfm_i2v_l20.py/yaml
│   └── jimeng_vgfm_t2v_l30_pro.py/yaml  # 新添加的工具
├── legacy/volc_sdk/              # 火山引擎 SDK
│   ├── base/
│   │   ├── auth.py
│   │   ├── service.py
│   │   └── util.py
│   └── VisualService.py          # 视觉服务 API 封装
└── _assets/                      # 资源文件（图标、截图）
```

## 核心概念

### 1. Dify 插件类型

Dify 支持三种插件类型：
- **Tool（工具）**: 提供特定功能的工具，如图像生成、搜索等
- **Model（模型）**: 提供 AI 模型能力，如 OpenAI、Anthropic
- **Extension（扩展）**: 提供 HTTP 服务端点

本项目是 **Tool 类型插件**。

### 2. 插件组成部分

#### manifest.yaml（插件清单）
定义插件的基本信息、资源需求、权限和扩展能力：

```yaml
version: 0.0.1                    # 插件版本
type: plugin                      # 类型：plugin 或 bundle
author: parkerwen                 # 作者（组织名）
name: volcengine_ai               # 插件名称
label:                            # 多语言显示名称
  en_US: 即梦
  zh_Hans: 即梦
icon: icon_s_en.svg               # 图标路径
resource:                         # 资源配置
  memory: 268435456               # 内存限制（字节）
  permission:                     # 权限申请
    tool:
      enabled: true
    endpoint:
      enabled: true
plugins:                          # 扩展能力列表
  tools:
    - provider/volcengine_ai.yaml # 工具提供者配置文件
meta:                             # 元数据
  version: 0.0.1
  arch: [amd64, arm64]            # 支持的架构
  runner:
    language: python
    version: "3.12"
    entrypoint: main              # 入口文件
```

#### Provider（提供者）

**volcengine_ai.yaml** - 定义凭证和工具列表：
```yaml
credentials_for_provider:         # 凭证配置
  AccessKeyID:
    type: secret-input
    required: true
  AccessKeySecret:
    type: secret-input
    required: true

identity:                         # 提供者身份信息
  name: volcengine_ai
  label:
    zh_Hans: 即梦

tools:                            # 工具列表
  - tools/jimeng_vgfm_t2v_l30_pro.yaml
```

**volcengine_ai.py** - 提供者实现：
```python
class VolcengineAiProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # 验证凭证有效性（可选实现）
        pass
```

#### Tool（工具）

每个工具由两个文件组成：

**1. YAML 配置文件** - 定义工具的元数据和参数

**2. Python 实现文件** - 实现工具的具体逻辑

## 新添加的工具分析：jimeng_vgfm_t2v_l30_pro

### 功能说明
即梦 AI 视频生成 3.0 Pro - 新一代视频生成 API，支持：
- 纯文本生成视频（T2V）
- 首帧图片+文本生成视频（I2V）
- 多镜头叙事能力
- 镜头切换、人物动作、物体运动轨迹

### 代码结构分析

#### 1. 类定义
```python
class JimengVGFMT2VL30ProTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
```
- 继承自 `Tool` 基类
- 实现 `_invoke` 方法，返回生成器

#### 2. 服务初始化
```python
visual_service = VisualService()
visual_service.set_ak(self.runtime.credentials.get("AccessKeyID", ""))
visual_service.set_sk(self.runtime.credentials.get("AccessKeySecret", ""))
```
- 创建火山引擎视觉服务实例
- 从运行时获取凭证

#### 3. 图片输入处理（支持三种方式）
```python
image_file: File = tool_parameters.get("image_file", None)  # 文件上传
image_url = tool_parameters.get("image_url", "")            # URL
binary_data_base64_str = tool_parameters.get("binary_data_base64_str", "")  # Base64
```

#### 4. 构建请求参数
```python
form = {
    "req_key": "jimeng_vgfm_t2v_l30_pro",  # API 标识
    "prompt": tool_parameters.get("prompt", ""),
    "seed": tool_parameters.get("seed", -1),
    "aspect_ratio": tool_parameters.get("aspect_ratio", "16:9"),
}
```

#### 5. 异步任务处理
```python
# 提交任务
response = visual_service.cv_sync2async_submit_task(form=form)
task_id = response.get("data", {}).get("task_id", "")

# 轮询结果
task_response = self._poll_for_result(visual_service, task_id)
```

#### 6. 结果返回
```python
video_url = task_response.get("data", {}).get("video_url", "")
blob = self._video_url_to_blob_stream(video_url)
yield self.create_blob_message(blob=blob, meta={"mime_type": "video/mp4"})
yield self.create_link_message(video_url)
yield self.create_json_message(task_response)
```

### 与其他工具的对比

#### 相似点（jimeng_vgfm_t2v_l20）
- 都使用异步任务模式
- 都支持视频生成
- 都有轮询机制

#### 新增功能（l30_pro 特有）
1. **首帧图片支持**：支持三种图片输入方式
2. **多镜头叙事**：`scene_switch` 参数
3. **视频时长控制**：`duration` 参数
4. **更强的语义理解**：支持复杂的文本指令

### 代码质量检查

✅ **优点**：
1. 代码结构清晰，逻辑完整
2. 支持多种图片输入方式
3. 错误处理得当
4. 与现有工具保持一致的代码风格

⚠️ **潜在改进点**：
1. 图片处理逻辑可以优化：
```python
# 当前代码
if image_file is not None:
    image_urls.append(image_file.url)
    binary_data_base64.append(base64.b64encode(image_file.blob).decode("utf-8"))
elif image_url:
    image_urls.append(image_url)
elif binary_data_base64_str:
    binary_data_base64.append(binary_data_base64_str)
```

建议：当 `image_file` 存在时，同时添加了 URL 和 Base64，但 API 可能只需要一种。

2. 错误消息可以更具体：
```python
# 当前
raise ToolProviderCredentialValidationError(str(e))

# 建议
raise ToolProviderCredentialValidationError(f"即梦AI API错误: {str(e)}")
```

## YAML 配置分析

### 参数定义示例

```yaml
parameters:
  - name: prompt                  # 参数名
    type: string                  # 类型：string, number, select, file
    required: true                # 是否必需
    label:                        # 多语言标签
      en_US: Prompt
      zh_Hans: 提示词
    human_description:            # 用户可见描述
      zh_Hans: 生成视频的提示词...
    llm_description:              # LLM 可见描述
    form: llm                     # 表单类型：llm 或 form
```

### 参数类型

1. **string**: 文本输入
2. **number**: 数字输入
3. **select**: 下拉选择
4. **file**: 文件上传

### form 字段说明

- `llm`: 由 LLM 自动填充（在对话中）
- `form`: 用户手动填写（在表单中）

## 开发流程

### 1. 本地开发调试

#### 配置环境变量（.env）
```bash
INSTALL_METHOD=remote
REMOTE_INSTALL_URL=debug.dify.ai:5003
REMOTE_INSTALL_KEY=your_debug_key
```

#### 运行插件
```bash
conda activate vs
python -m main
```

### 2. 测试插件

在 Dify 实例中：
1. 刷新插件管理页面
2. 找到标记为 "debugging" 的插件
3. 配置 AccessKey 和 SecretKey
4. 在工作流或聊天流中测试

### 3. 打包插件

```bash
# 安装 dify-plugin CLI
pip install dify-plugin

# 打包插件
dify-plugin plugin package .
```

生成 `plugin.difypkg` 文件。

### 4. 导入 Dify

1. 登录 Dify 平台
2. 进入"插件"管理页面
3. 点击"导入插件"
4. 上传 `plugin.difypkg` 文件
5. 配置凭证并启用

## 最佳实践

### 1. 工具命名规范
- 类名：大驼峰 + Tool 后缀（如 `JimengVGFMT2VL30ProTool`）
- 文件名：小写 + 下划线（如 `jimeng_vgfm_t2v_l30_pro.py`）

### 2. 参数设计
- 必需参数放在前面
- 提供合理的默认值
- 使用 select 类型限制选项

### 3. 错误处理
- 使用 `ToolProviderCredentialValidationError` 处理凭证错误
- 提供清晰的错误消息
- 记录详细的日志

### 4. 异步任务处理
- 设置合理的超时时间（如 300 秒）
- 使用轮询间隔（如 10 秒）
- 提供任务状态反馈

### 5. 结果返回
- 使用 `yield` 返回多个消息
- 提供多种格式：blob、link、json
- 设置正确的 MIME 类型

## 常见问题

### Q1: 如何添加新工具？
1. 在 `tools/` 目录创建 `.py` 和 `.yaml` 文件
2. 在 `provider/volcengine_ai.yaml` 的 `tools` 列表中添加
3. 实现工具逻辑并测试

### Q2: 如何处理文件上传？
```python
from dify_plugin.file.file import File

image_file: File = tool_parameters.get("image_file", None)
if image_file:
    url = image_file.url
    blob = image_file.blob
    mime_type = image_file.mime_type
```

### Q3: 如何返回不同类型的消息？
```python
# 文本消息
yield self.create_text_message("Hello")

# JSON 消息
yield self.create_json_message({"key": "value"})

# 链接消息
yield self.create_link_message("https://example.com")

# 二进制消息（图片、视频等）
yield self.create_blob_message(blob=data, meta={"mime_type": "video/mp4"})
```

### Q4: Python 版本要求？
- 开发：Python 3.11+（SDK 要求）
- 运行：在 manifest.yaml 中指定（本项目为 3.12）

## 参考资源

- [Dify 官方文档](https://docs.dify.ai/)
- [插件开发指南](https://docs.dify.ai/plugins)
- [火山引擎 API 文档](https://www.volcengine.com/docs)
- [项目 GUIDE.md](./GUIDE.md)

## 总结

本项目展示了一个完整的 Dify Tool 插件开发流程。新添加的 `jimeng_vgfm_t2v_l30_pro` 工具：
- ✅ 代码结构正确
- ✅ 参数配置完整
- ✅ 与现有工具风格一致
- ✅ 支持多种输入方式
- ✅ 异步任务处理完善

可以直接打包使用！
