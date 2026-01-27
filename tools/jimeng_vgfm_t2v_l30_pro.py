from collections.abc import Generator
from typing import Any, Union
import requests
import time
import base64

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin.errors.tool import ToolProviderCredentialValidationError
from dify_plugin.file.file import File

from legacy.volc_sdk.VisualService import VisualService


class JimengVGFMT2VL30ProTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        visual_service = VisualService()

        visual_service.set_ak(self.runtime.credentials.get("AccessKeyID", ""))
        visual_service.set_sk(
            self.runtime.credentials.get("AccessKeySecret", "")
        )

        # 参数验证: 图片参数互斥，prompt 可以单独使用或与图片参数组合
        prompt = tool_parameters.get("prompt", "")
        binary_data_base64_str = tool_parameters.get("binary_data_base64_str", "")
        image_url = tool_parameters.get("image_url", "")
        image_file = tool_parameters.get("image_file", None)
        
        # 处理 image_file 参数的特殊情况
        # 在某些情况下，Dify 可能传递字符串而不是 File 对象
        if image_file is not None and isinstance(image_file, str):
            # 如果是字符串 'variable'，说明用户没有实际上传文件
            if image_file == 'variable' or image_file == '':
                image_file = None
        
        # 统计图片参数
        image_params = []
        if binary_data_base64_str:
            image_params.append("binary_data_base64_str")
        if image_url:
            image_params.append("image_url")
        if image_file is not None:
            image_params.append("image_file")
        
        # 验证：图片参数只能选一个
        if len(image_params) > 1:
            raise ToolProviderCredentialValidationError(
                f"图片参数只能选择一种，但您同时填写了: {', '.join(image_params)}。请只选择 binary_data_base64_str、image_url 或 image_file 之一。"
            )
        
        # 验证：至少需要 prompt 或一个图片参数
        if not prompt and len(image_params) == 0:
            raise ToolProviderCredentialValidationError(
                "必须提供 prompt(文本提示词) 或图片参数(binary_data_base64_str/image_url/image_file)之一"
            )

        # 支持首帧图片输入
        image_urls = []
        binary_data_base64 = []
        
        if image_file is not None:
            # 优先使用 binary_data_base64（从 blob 编码），这是最可靠的方式
            binary_data_base64.append(
                base64.b64encode(image_file.blob).decode("utf-8")
            )
            # 只有当 URL 是完整 URL（以 http:// 或 https:// 开头）时，才添加到 image_urls
            if image_file.url and (image_file.url.startswith("http://") or image_file.url.startswith("https://")):
                image_urls.append(image_file.url)
        elif image_url:
            # 只有当 image_url 是完整 URL 时，才使用
            if image_url.startswith("http://") or image_url.startswith("https://"):
                image_urls.append(image_url)
            else:
                raise ToolProviderCredentialValidationError(
                    f"图片 URL 格式无效: {image_url}。URL 必须以 'http://' 或 'https://' 开头"
                )
        elif binary_data_base64_str:
            binary_data_base64.append(binary_data_base64_str)

        # 构建请求参数
        form = {
            "req_key": "jimeng_ti2v_v30_pro",
            "seed": tool_parameters.get("seed", -1),
            "aspect_ratio": tool_parameters.get("aspect_ratio", "16:9"),
        }
        
        # 添加 prompt（如果有）
        if prompt:
            form["prompt"] = prompt
        
        # 添加图片参数（如果有）
        if len(binary_data_base64) > 0:
            form["binary_data_base64"] = binary_data_base64
        if len(image_urls) > 0:
            form["image_urls"] = image_urls

        # 支持多镜头叙事参数（如果API支持）
        scene_switch = tool_parameters.get("scene_switch", "")
        if scene_switch:
            form["scene_switch"] = scene_switch

        # 支持视频帧数参数 (frames 而不是 duration)
        frames = tool_parameters.get("frames", None)
        if frames is not None:
            form["frames"] = frames

        try:
            response = visual_service.cv_sync2async_submit_task(form=form)
            code = response.get("code", -1)
            if code == 10000:
                task_id = response.get("data", {}).get("task_id", "")
                if task_id:
                    task_response = self._poll_for_result(
                        visual_service, task_id)
                    video_url = task_response.get("data", {}).get("video_url", "")
                    if video_url:
                        # 只返回视频链接,不下载视频(避免 SSL 递归问题)
                        yield self.create_link_message(video_url)
                        # 尝试下载视频,如果失败则跳过
                        try:
                            blob = self._video_url_to_blob_stream(video_url)
                            yield self.create_blob_message(blob=blob, meta={"mime_type": "video/mp4"})
                        except Exception as download_error:
                            # 下载失败不影响整体流程,只记录错误
                            print(f"Warning: Failed to download video: {download_error}")
                    yield self.create_json_message(task_response)
            yield self.create_json_message(response)
        except Exception as e:
            raise ToolProviderCredentialValidationError(str(e))

    def _poll_for_result(self, visual_service: VisualService, task_id: str) -> dict:
        timeout, start_time = 300, time.time()
        form = {
            "req_key": "jimeng_ti2v_v30_pro",
            "task_id": task_id,
        }
        while True:
            try:
                response = visual_service.cv_sync2async_get_result(form=form)
                code = response.get("code", -1)
                status = response.get("data", {}).get("status", "")
                if code == 10000:
                    if status == "done":
                        return response
                    else:
                        if time.time() - start_time > timeout:
                            raise Exception(
                                "即梦AI API超时: 请求耗时过长"
                            )
                        else:
                            time.sleep(10)
            except Exception as e:
                raise ToolProviderCredentialValidationError(str(e))

    def _video_url_to_blob_stream(self, video_url: str) -> bytes:
        response = requests.get(video_url, stream=True)
        response.raise_for_status()
        blob = b''
        for chunk in response.iter_content(chunk_size=8192):
            blob += chunk
        return blob
