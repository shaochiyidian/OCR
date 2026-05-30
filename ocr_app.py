import streamlit as st
import requests
import base64
from PIL import Image
import io

# 配置Ollama API端点
OLLAMA_API_URL = "http://localhost:11434/api/generate"

def image_to_base64(image):
    """将PIL图像转换为base64编码"""
    buffered = io.BytesIO()
    image.save(buffered, format=image.format if image.format else "PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return img_str

def extract_text_from_image(image, custom_prompt=None):
    """使用Llama 3.2-Vision模型从图像中提取文本"""
    # 将图像转换为base64
    image_base64 = image_to_base64(image)

    # 使用自定义提示或默认提示
    prompt = custom_prompt if custom_prompt else "Extract all visible text from this image. Return only the extracted text, nothing else."

    # 准备请求数据
    data = {
        "model": "llama3.2-vision",
        "prompt": prompt,
        "stream": False,
        "images": [image_base64]
    }

    try:
        # 发送请求到Ollama API
        response = requests.post(OLLAMA_API_URL, json=data)
        response.raise_for_status()

        # 解析响应
        result = response.json()
        return result.get("response", "")
    except Exception as e:
        st.error(f"Error extracting text: {str(e)}")
        return ""

def main():
    st.title("OCR Assistant with Llama 3.2-Vision")
    st.write("Upload an image to extract text using Llama 3.2-Vision")

    # 侧边栏配置
    st.sidebar.header("Configuration")

    # 模型选择
    model_options = ["llama3.2-vision"]
    selected_model = st.sidebar.selectbox("Select Model", model_options, index=0)

    # 自定义提示
    custom_prompt = st.sidebar.text_area(
        "Custom Prompt",
        "Extract all visible text from this image. Return only the extracted text, nothing else.",
        height=100
    )

    # 文件上传组件
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        # 显示上传的图像
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        # 显示图像信息
        st.subheader("Image Information")
        st.write(f"Format: {image.format}")
        st.write(f"Size: {image.size}")
        st.write(f"Mode: {image.mode}")

        # 运行OCR按钮
        col1, col2 = st.columns(2)

        with col1:
            if st.button("Extract Text", key="extract"):
                with st.spinner("Extracting text..."):
                    extracted_text = extract_text_from_image(image, custom_prompt)

                if extracted_text:
                    st.success("Text extraction completed!")
                    st.subheader("Extracted Text")
                    st.text_area("", value=extracted_text, height=200, key="extracted_text")
                else:
                    st.warning("No text was extracted from the image.")

        with col2:
            if st.button("Summarize Content", key="summarize"):
                with st.spinner("Analyzing and summarizing..."):
                    summary_prompt = "Analyze this image and provide a summary of its content. If there is text, extract and summarize it. If it's a picture, describe what you see."
                    summary = extract_text_from_image(image, summary_prompt)

                if summary:
                    st.success("Analysis completed!")
                    st.subheader("Content Summary")
                    st.text_area("", value=summary, height=200, key="summary")
                else:
                    st.warning("Could not analyze the image.")

if __name__ == "__main__":
    main()
