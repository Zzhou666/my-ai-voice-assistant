# 本地AI智能语音对话系统
基于 Python + Ollama + Llama3 的离线语音助手（毕业设计）

## 功能介绍
- 语音输入识别
- 本地大模型对话
- AI回答语音播报
- 可视化界面（PyQt5）
- 全程离线运行，保护隐私

## 技术栈
- Python
- PyQt5
- Ollama + Llama3
- Faster-Whisper 语音识别
- pyttsx3 语音合成

## 运行方法
1. 安装依赖
pip install -r requirements.txt

2. 启动 Ollama
ollama pull llama3
ollama serve

3. 运行主程序
python allm_v1.0.py