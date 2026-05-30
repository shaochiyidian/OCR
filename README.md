<<<<<<< HEAD
# OCR
本地私有化 OCR 助手｜Llama 3.2-Vision 一键部署
=======
# OCR Assistant with Llama 3.2-Vision

This is a simple OCR (Optical Character Recognition) application built with Streamlit and Llama 3.2-Vision model via Ollama.

## Features

- Extract text from images using Llama 3.2-Vision
- Summarize image content
- Customizable prompts for different OCR tasks
- Support for JPG, JPEG, and PNG formats

## Prerequisites

1. Python 3.8 or higher
2. Ollama installed and running
3. Llama 3.2-Vision model downloaded

## Installation

1. Clone this repository:
   ```
   git clone https://github.com/MinimalDevops/llama-ocr.git
   cd llama-ocr
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Install Ollama from [https://ollama.com/](https://ollama.com/)

5. Pull the Llama 3.2-Vision model:
   ```
   ollama pull llama3.2-vision
   ```

## Usage

1. Start the Ollama server:
   ```
   ollama serve
   ```

2. Run the Streamlit app:
   ```
   streamlit run ocr_app.py
   ```

3. Open your browser and go to the URL provided by Streamlit (usually http://localhost:8501)

4. Upload an image and click "Extract Text" or "Summarize Content"

## Custom Prompts

You can customize the OCR behavior by modifying the prompt in the sidebar:
- For simple text extraction: "Extract all visible text from this image. Return only the extracted text, nothing else."
- For structured data: "Extract any tables, forms, or structured data from this image and format it as JSON."
- For translation: "Extract text from this image and translate it to English."

## Troubleshooting

1. If you get a connection error, make sure Ollama is running:
   ```
   ollama serve
   ```

2. If the model is not found, make sure you have pulled it:
   ```
   ollama pull llama3.2-vision
   ```

3. Check if the model is running:
   ```
   ollama ps
   ```

## License

This project is licensed under the MIT License.
>>>>>>> dc49806 (first commit)
