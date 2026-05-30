# OCR Assistant 使用指南

## 项目位置

项目文件位于: `\llama-ocr`

## 项目结构

```
llama-ocr\
├── README.md          # 项目说明文档
├── ocr_app.py         # 主要的Streamlit应用代码
├── requirements.txt   # Python依赖列表
├── run.bat            # Windows启动脚本
└── run.sh             # Linux/Mac启动脚本
```

## 当前状态

1. 项目文件已创建完成
2. Python环境已确认可用
3. 必要的依赖包已安装 (streamlit, requests, Pillow)
4. Llama 3.2-Vision模型正在下载中

## 下载完成后操作步骤

1. 验证模型安装:
   ```
   ollama list
   ```
   应该会显示`llama3.2-vision`模型

2. 测试模型:
   ```
   ollama run llama3.2-vision
   ```

3. 运行OCR应用:
   ```
   cd G:\edge\llama-ocr
   streamlit run ocr_app.py
   ```

## 快速启动

- Windows用户: 双击运行 `run.bat`
- Linux/Mac用户: 执行 `./run.sh`

## 访问应用

启动后，在浏览器中打开: http://localhost:8501

## 功能说明

1. 上传图片文件 (JPG, JPEG, PNG)
2. 点击"Extract Text"提取图片中的文字
3. 点击"Summarize Content"获取图片内容摘要
4. 使用侧边栏自定义提示词以获得不同类型的输出