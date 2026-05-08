```markdown
# CLIP 文本生成图像（课程项目）

## 简介
本项目实现基于 CLIP 和轻量级 Stable Diffusion 的文本生成图像，并利用 CLIP 相似度对候选图像进行筛选。

## 运行环境
- Python 3.10+
- 建议使用 NVIDIA GPU（或 Google Colab）

## 快速开始
```bash
pip install -r requirements.txt
python generate.py
```

## 实验结果
| 提示词 | CLIP 相似度 |
|--------|------------|
| a cute cat wearing a wizard hat | 0.3700 |
| futuristic city with flying cars, cyberpunk | 0.3199 |
| oil painting of mountain lake at sunset | 0.3593 |

## 日志
见 `logs/generation.log`

## 许可证
仅供课程学习使用。
```
