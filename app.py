"""
Healthcare AI Chatbot - Flask Backend
Python 3.12.3
"""

from flask import Flask, render_template, request, jsonify
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import os
import json
from datetime import datetime

app = Flask(__name__)

# ===================================================
# CẤU HÌNH
# ===================================================
MODEL_PATH = "./healthcare_chatbot_model"  # Đường dẫn đến model đã train
MAX_LENGTH = 200
TEMPERATURE = 0.7
TOP_P = 0.9

# ===================================================
# LOAD MODEL VÀ TOKENIZER
# ===================================================
print("🤖 Loading Healthcare AI model...")

try:
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_PATH,
        torch_dtype=torch.float32,
        low_cpu_mem_usage=True
    )
    
    # Chuyển sang GPU nếu có
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = model.to(device)
    model.eval()  # Set về evaluation mode
    
    print(f"✅ Model loaded successfully on {device}!")
    
except Exception as e:
    print(f"❌ Error loading model: {e}")
    print("⚠️ Please make sure 'healthcare_chatbot_model' folder is in the same directory")
    model = None
    tokenizer = None

# ===================================================
# LỊCH SỬ CHAT (Lưu trong memory)
# ===================================================
chat_history = []

# ===================================================
# HÀM TẠO PHẢN HỒI
# ===================================================
def generate_response(question):
    """
    Tạo câu trả lời từ model
    """
    if model is None or tokenizer is None:
        return "❌ Model chưa được load. Vui lòng kiểm tra lại."
    
    try:
        # Format prompt
        prompt = f"Người dùng: {question}\nBác sĩ:"
        
        # Tokenize
        inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
        
        # Generate
        with torch.no_grad():
            outputs = model.generate(
                inputs['input_ids'],
                max_length=MAX_LENGTH,
                num_return_sequences=1,
                temperature=TEMPERATURE,
                top_p=TOP_P,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id,
                eos_token_id=tokenizer.eos_token_id,
                early_stopping=True
            )
        
        # Decode
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Lấy phần trả lời sau "Bác sĩ:"
        if "Bác sĩ:" in response:
            answer = response.split("Bác sĩ:")[-1].strip()
        else:
            answer = response.strip()
        
        # Làm sạch câu trả lời
        answer = answer.split("Người dùng:")[0].strip()  # Loại bỏ phần tiếp theo nếu có
        
        return answer if answer else "Xin lỗi, tôi không thể trả lời câu hỏi này. Vui lòng thử lại."
        
    except Exception as e:
        print(f"Error generating response: {e}")
        return f"⚠️ Đã xảy ra lỗi: {str(e)}"

# ===================================================
# ROUTES
# ===================================================

@app.route('/')
def home():
    """Trang chủ"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """API endpoint xử lý chat"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'status': 'error',
                'message': 'Vui lòng nhập câu hỏi!'
            }), 400
        
        # Tạo phản hồi từ model
        bot_response = generate_response(user_message)
        
        # Lưu vào lịch sử
        chat_entry = {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'user_message': user_message,
            'bot_response': bot_response
        }
        chat_history.append(chat_entry)
        
        # Giới hạn lịch sử 100 tin nhắn
        if len(chat_history) > 100:
            chat_history.pop(0)
        
        return jsonify({
            'status': 'success',
            'response': bot_response,
            'timestamp': chat_entry['timestamp']
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/history', methods=['GET'])
def get_history():
    """Lấy lịch sử chat"""
    return jsonify({
        'status': 'success',
        'history': chat_history
    })

@app.route('/clear', methods=['POST'])
def clear_history():
    """Xóa lịch sử chat"""
    global chat_history
    chat_history = []
    return jsonify({
        'status': 'success',
        'message': 'Lịch sử đã được xóa'
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Kiểm tra trạng thái server"""
    model_status = "loaded" if model is not None else "not_loaded"
    device_status = "cuda" if torch.cuda.is_available() else "cpu"
    
    return jsonify({
        'status': 'running',
        'model': model_status,
        'device': device_status,
        'chat_count': len(chat_history)
    })

# ===================================================
# CHẠY APP
# ===================================================
if __name__ == '__main__':
    print("\n" + "="*50)
    print("🏥 HEALTHCARE AI CHATBOT SERVER")
    print("="*50)
    print(f"📍 Server: http://localhost:5000")
    print(f"🤖 Model: {MODEL_PATH}")
    print(f"💻 Device: {'GPU (CUDA)' if torch.cuda.is_available() else 'CPU'}")
    print("="*50 + "\n")
    
    # Chạy Flask app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,  # Tắt debug=False khi deploy production
        threaded=True
    )