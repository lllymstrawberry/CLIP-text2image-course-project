```python
# -*- coding: utf-8 -*-
"""CLIP-based text-to-image generation with candidate ranking."""

import torch
import logging
from diffusers import StableDiffusionPipeline
from transformers import CLIPProcessor, CLIPModel
from PIL import Image

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(_ name_ )

# 设备选择
device = "cuda" if torch.cuda.is_available() else "cpu"
logger.info(f"当前使用设备: {device}")

# 加载 CLIP 模型
clip_model_id = "openai/clip-vit-base-patch32"
clip_model = CLIPModel.from_pretrained(clip_m odel_i d).to(device)
clip_processor = CLIPProcessor.from_pretrained(clip_m odel_i d)logger.info("CLIP 模型加载完成")

# 加载轻量级 Stable Diffusion
sd_model_id = "OFA-Sys/small-stable-diffusion-v0"
pipe = StableDiffusionPipeline.from_pretrained(
    sd_model_id,
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
).to(device)
logger.info("扩散模型加载完成")

def get_tensor_from_output(output):
    """兼容不同 transformers 版本的输出提取"""
    if isinstance(output, torch.Tensor):
        return output
    if hasattr(output, "pooler_output"):
        return output.pooler_output
    if hasattr(output, "last_hidden_state"):
        return output.last_hidden_state[:, 0, :]
    return output[0] if isinstance(output, (list, tuple)) else output

def generate_best(prompt, num_candidates=3):
    logger.info(f"正在处理提示词: {prompt}")
    logger.info(f"正在生成 {num_candidates} 张候选图...")
    images = pipe(prompt, num_images_per_prompt=num_candidates).images

    # 文本特征
    text_inputs = clip_processor(text=[prompt], return_tensors="pt", padding=True).to(device)
    with torch.no_grad():
        raw_text = clip_model.get_text_features(**text_i nputs)text_e mbeds=get_t ensor_f rom_o utput(raw_t ext)text_e mbeds=text_e mbeds/text_e mbeds.norm(p=2, dim=-1, keepdim=True)

    best_score = -1.0
    best_img = None
    for idx, img in enumerate(images):
        img_inputs = clip_processor(images=img, return_tensors="pt").to(device)
        with torch.no_grad():
            raw_img = clip_model.get_image_features(**img_i nputs)img_e mbeds=get_t ensor_f rom_o utput(raw_i mg)img_e mbeds=img_e mbeds/img_e mbeds.norm(p=2, dim=-1, keepdim=True)
        sim = torch.cosine_similarity(text_e mbeds,img_e mbeds).item()
        logger.info(f" -> 候选图 {idx+1} 相似度得分: {sim:.4f}")
        if sim > best_score:
            best_score = sim
            best_img = img

    print(f"【最终选择】最匹配的图像得分: {best_score:.4f}")
    # 可选：显示图像（如果在Jupyter中）
    # display(best_i mg)best_i mg.save(f"outputs/{prompt[:20].replace('','_').png")
    return best_img, best_score

ifname== "main":
import os
os.makedirs("outputs", exist_ok=True)
prompts = [
"a cute cat wearing a wizard hat",
"futuristic city with flying cars, cyberpunk",
"oil painting of mountain lake at sunset"
]
for p in prompts:
print"\n"+"="*40
generate_best(p,num_c andidates=3)

