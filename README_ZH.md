# Dify 火山引擎AI插件

<p align="center">
  <img src="_assets/icon_s_en.svg" alt="火山引擎AI" width="120"/>
</p>

<p align="center">
  <strong>为 Dify 提供强大的视觉AI能力</strong>
</p>

<p align="center">
  简体中文 | <a href="README.md">English</a>
</p>

## 📖 概述

火山引擎AI插件将[火山引擎（Volcengine）](https://www.volcengine.com/)的即梦AI系列模型集成到Dify中，提供专业级的视觉AI能力，包括文生图、图生图、文生视频、图生视频等功能。

## ✨ 功能特性

### 7个专业AI视觉工具

#### 🎨 图像生成工具

1. **高美感通用3.0文生图 (HighAesGeneralV30LZT2I)**
   - 基于字节跳动视觉大模型的新一代文生图模型
   - 支持2048以下分辨率直出
   - 显著提升图文理解、结构准确性和美学表现

2. **人像写真 (I2IPortraitPhoto)**
   - 基于单张真人照片生成多样化写真照片
   - 支持文本引导的风格转换
   - 适用于互动娱乐、照片特效、电商营销

3. **智能绘画3.0 (SeededitV30)**
   - 先进的图生图编辑模型
   - 精准遵循编辑指令，有效保留图像内容
   - 擅长处理真实图像，保持人物特征和细节

4. **即梦高美感通用2.1 (JimengHighAESGeneralV21L)**
   - 准确理解文本生成高美学图像
   - 支持中英文字符渲染
   - 实现"所见即所想"的创意表达

#### 🎬 视频生成工具

5. **即梦视频生成2.0 - 文生视频 (JimengVGFMT2VL20)**
   - 纯文本生成视频
   - 深度理解文本指令
   - 支持多维参数精细调节

6. **即梦视频生成2.0 - 图生视频 (JimengVGFMI2VL20)**
   - 首帧图片生成视频
   - 专业级视频生成体验
   - 出色的视觉流畅度

7. **即梦视频生成3.0 Pro (JimengVGFMT2VL30Pro)** ⭐ **最新**
   - **多镜头叙事能力**：支持复杂镜头切换、人物动作、物体运动轨迹
   - **双模式支持**：文生视频和图生视频
   - **灵活参数配置**：6种宽高比（16:9、9:16、1:1、4:3、3:4、21:9），2种时长（5秒/10秒）
   - **多种输入方式**：文件上传、URL、Base64
   - **高质量输出**：增强的语义理解和视频质量

## 🚀 快速开始

### 前置条件

1. **注册火山引擎账号**并完成实名认证
   - [账号注册指南](https://www.volcengine.com/docs/6261/64925?lang=zh)
   - [实名认证指南](https://www.volcengine.com/docs/6261/64935?lang=zh)

2. **在火山引擎控制台激活服务**
   - 访问[火山引擎控制台](https://console.volcengine.com/home)
   - 激活您需要的视觉AI服务

3. **获取API凭证**
   - 获取 AccessKeyID 和 AccessKeySecret
   - [如何获取 AccessKey](https://www.volcengine.com/docs/6291/65568?lang=zh)

### 安装步骤

1. **从 Dify 插件市场安装**
   - 进入 Dify 插件市场
   - 搜索"火山引擎AI"或"即梦"
   - 点击"安装"

2. **配置凭证**
   - 进入 工具 > 即梦 > 授权
   - 输入您的 AccessKeyID 和 AccessKeySecret
   
   ![配置截图](./_assets/v_1.png)

### 使用方法

火山引擎AI工具可用于：
- ✅ 聊天流应用
- ✅ 工作流应用
- ✅ Agent 应用

![使用示例](./_assets/v_2.png)

#### 在工作流中添加工具

1. 打开您的聊天流或工作流应用
2. 添加工具节点
3. 从工具列表中选择"即梦"
4. 选择您要使用的具体工具
5. 配置参数

![工具节点](./_assets/v_3.png)

## 📚 工具详解

### 文生视频示例 (JimengVGFMT2VL30Pro)

```yaml
参数配置:
  prompt: "一只可爱的小猫在花园里玩耍，阳光明媚，镜头缓慢推进"
  seed: -1
  frames: 121  # 5秒视频
  aspect_ratio: "16:9"
```

### 图生视频示例 (JimengVGFMT2VL30Pro)

```yaml
参数配置:
  image_file: [上传图片文件]
  seed: -1
  frames: 241  # 10秒视频
  aspect_ratio: "9:16"  # 适合抖音、Instagram Stories
```

### 多镜头叙事示例

```yaml
参数配置:
  prompt: "千军万马奔腾而来"
  scene_switch: "镜头1: 远景全景(0-3秒), 镜头2: 中景推进(3-7秒), 镜头3: 特写细节(7-10秒)"
  frames: 241
  aspect_ratio: "21:9"  # 电影感超宽屏
```

## 🔧 技术特点

- ✅ **完整的SDK集成**：基于火山引擎官方SDK
- ✅ **异步任务处理**：智能轮询机制，支持长时间任务
- ✅ **参数验证**：完善的参数互斥验证
- ✅ **多语言支持**：中文、英文、葡萄牙语
- ✅ **错误处理**：友好的错误提示和异常处理
- ✅ **安全认证**：HMAC-SHA256签名认证

## 🎯 适用场景

- 🎨 **内容创作**：自媒体、短视频制作、营销素材生成
- 🎬 **视频制作**：广告片、宣传片、产品演示视频
- 🖼️ **图像设计**：海报设计、插画创作、产品图生成
- 📸 **照片处理**：人像美化、风格转换、图像编辑
- 🤖 **AI应用**：智能客服、虚拟助手、创意工具

## 🙏 致谢

本插件基于 [@parkerwen](https://github.com/parkerwen) 开发的原始火山引擎AI插件进行扩展。

**特别感谢 parkerwen** 为Dify社区贡献了优秀的插件基础框架，包括：
- 完整的SDK集成
- 规范的代码结构
- 详细的文档
- 多个实用的AI工具

在此基础上，我们新增了即梦AI-视频生成3.0 Pro工具，进一步丰富了插件功能。

**原作者**: parkerwen  
**扩展开发**: shaoruidong

## 📄 许可证

MIT License

## 🔗 相关链接

- [火山引擎官网](https://www.volcengine.com/)
- [即梦AI视频生成3.0 Pro API文档](https://www.volcengine.com/docs/85621/1777001?lang=zh)
- [Dify插件开发文档](https://docs.dify.ai/plugins)
- [插件源代码](https://github.com/shaoruidong/dify-plugin-volcengine-ai)
- [问题反馈](https://github.com/shaoruidong/dify-plugin-volcengine-ai/issues)

## 📝 版本历史

### v0.0.1 (2025-01-22)

**新增**
- ✨ 新增即梦AI-视频生成3.0 Pro工具
- ✨ 支持文生视频和图生视频双模式
- ✨ 支持多镜头叙事和镜头切换描述
- ✨ 支持多种宽高比选择（6种）
- ✨ 支持视频时长控制（5秒/10秒）
- ✨ 支持三种图片输入方式

**优化**
- 🔧 完善参数互斥验证逻辑
- 🔧 优化错误提示信息
- 🔧 改进异步任务处理机制
- 🔧 增强参数说明文档

**修复**
- 🐛 修复file类型参数在工作流中的验证问题
- 🐛 修复SSL递归错误（视频下载失败不影响整体流程）

---

**用 ❤️ 为 Dify 社区打造**
