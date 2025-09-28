# imageoutput.py
# 图像输出模块
import os
from typing import Optional
from PIL import Image

# -------- Option A: 使用线上 API（OpenAI / DALL·E / 其他） --------
# 需要安装: pip install openai requests pillow
def generate_image_via_api(prompt: str, out_path: str = "output.png", api_key: Optional[str] = None) -> str:
    """
    用线上 API 生成图片的示例（以 OpenAI 风格接口为例，替换为你实际使用的服务）。
    返回保存文件路径。
    注意：替换 URL、headers、payload 为阁下实际的图像 API 文档要求。
    """
    import requests
    if api_key is None:
        api_key = os.getenv("OPENAI_API_KEY")  # 或阁下的服务KEY

    url = "https://api.openai.com/v1/images/generations"  # 根据阁下用的服务调整
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {"prompt": prompt, "n": 1, "size": "1024x1024"}

    resp = requests.post(url, json=payload, headers=headers, timeout=60)
    resp.raise_for_status()
    data = resp.json()

    # 下面的处理根据 API 返回格式改动
    # 现在提供返回 base64 或一个图片 URL 这两种情况的解决方法
    if "data" in data and data["data"] and "b64_json" in data["data"][0]:
        import base64
        b64 = data["data"][0]["b64_json"]
        img_data = base64.b64decode(b64)
        with open(out_path, "wb") as f:
            f.write(img_data)
        return out_path
    elif "data" in data and data["data"] and "url" in data["data"][0]:
        img_url = data["data"][0]["url"]
        r = requests.get(img_url)
        r.raise_for_status()
        with open(out_path, "wb") as f:
            f.write(r.content)
        return out_path
    else:
        raise RuntimeError("无法解析图像API返回，请检查返回结构：\n" + str(data))


# -------- Option B: 本地 diffusers（推荐研究/离线场景） --------
# 需要安装: pip install diffusers transformers accelerate safetensors torch pillow
def generate_image_local_diffusers(prompt: str, out_path="output_local.png",
                                   model_name="runwayml/stable-diffusion-v1-5",
                                   height=512, width=512, num_inference_steps=25, guidance_scale=7.5,
                                   device="cuda"):
    """
    使用 Hugging Face diffusers 在本地生成图片（需要 GPU + 显存）。
    model_name 可以替换为阁下青睐的本地可用的 sd 模型。
    """
    try:
        from diffusers import StableDiffusionPipeline
        import torch
    except Exception as e:
        raise RuntimeError(
            "请先安装 diffusers/torch: pip install diffusers transformers accelerate safetensors torch pillow") from e

    pipe = StableDiffusionPipeline.from_pretrained(model_name, torch_dtype=torch.float16 if device.startswith(
        "cuda") else torch.float32)
    if device.startswith("cuda"):
        pipe = pipe.to(device)
    # 若模型较大可启用安全/优化选项：pipe.enable_xformers_memory_efficient_attention()

    image = pipe(prompt, height=height, width=width, guidance_scale=guidance_scale,
                 num_inference_steps=num_inference_steps).images[0]
    image.save(out_path)
    return out_path


# -------- 小工具：显示图片或返回 PIL 对象 --------
def load_image(path: str) -> Image.Image:
    return Image.open(path)


def show_image(path: str):
    img = load_image(path)
    img.show()
