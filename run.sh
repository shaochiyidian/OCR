#!/bin/bash

echo "Starting OCR Assistant with Llama 3.2-Vision..."

echo ""
echo "Step 1: Starting Ollama server..."
ollama serve &

echo ""
echo "Step 2: Waiting for Ollama to start..."
sleep 10

echo ""
echo "Step 3: Running Streamlit app..."
streamlit run ocr_app.py

echo ""
echo "Setup complete! If the app didn't open automatically, navigate to http://localhost:8501 in your browser."