#!/usr/bin/env python3
"""
检查Ollama模型下载状态的脚本
"""

import subprocess
import time

def check_model_status():
    """检查模型状态"""
    try:
        # 尝试列出模型
        result = subprocess.run(['ollama', 'list'], capture_output=True, text=True, timeout=10)
        print("当前已安装的模型:")
        print(result.stdout)

        # 检查是否包含llama3.2-vision
        if 'llama3.2-vision' in result.stdout:
            print("✓ Llama 3.2-Vision 模型已安装完成!")
            return True
        else:
            print("ⓘ Llama 3.2-Vision 模型仍在下载中...")
            return False
    except subprocess.TimeoutExpired:
        print("⚠ 检查超时，请稍后再试")
        return False
    except Exception as e:
        print(f"错误: {e}")
        return False

if __name__ == "__main__":
    print("检查Ollama模型状态...")
    check_model_status()