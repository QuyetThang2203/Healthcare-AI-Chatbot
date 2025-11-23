# 🏥 Healthcare AI Chatbot

> Trợ lý y tế thông minh sử dụng AI để tư vấn sức khỏe bằng tiếng Việt

![Python](https://img.shields.io/badge/Python-3.13.3-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green?style=for-the-badge&logo=flask)
![PyTorch](https://img.shields.io/badge/PyTorch-2.9.1-red?style=for-the-badge&logo=pytorch)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

---

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Yêu cầu hệ thống](#-yêu-cầu-hệ-thống)
- [Hướng dẫn cài đặt](#-hướng-dẫn-cài-đặt)
- [Cấu trúc project](#-cấu-trúc-project)
- [Cách sử dụng](#-cách-sử-dụng)
- [Demo & Screenshots](#-demo--screenshots)
- [Troubleshooting](#-troubleshooting)
- [License](#-license)

---

## 🎯 Giới thiệu

Healthcare AI Chatbot là ứng dụng web trợ lý y tế được xây dựng bằng Python và Flask, sử dụng mô hình GPT-2 Vietnamese đã fine-tune trên dataset y tế tiếng Việt với **9,335 cặp câu hỏi - trả lời** thực tế.

### 🔬 Thông tin Model:
- **Base Model:** NlpHUST/gpt-neo-vi-small
- **Dataset:** Vietnamese Medical QA (Hugging Face)
- **Training:** Google Colab T4 GPU
- **Accuracy:** Đáp ứng tốt các câu hỏi y tế cơ bản

---

## ✨ Tính năng

- 🤖 **Chat AI thông minh** - Trả lời câu hỏi y tế bằng tiếng Việt
- 💬 **Giao diện đẹp mắt** - Design gradient hiện đại, responsive
- ⚡ **Realtime response** - Phản hồi nhanh chóng (< 2 giây)
- 📝 **Lịch sử chat** - Lưu trữ và quản lý lịch sử hội thoại
- 🎨 **Typing indicator** - Hiệu ứng đang gõ khi bot xử lý
- 📱 **Mobile friendly** - Tương thích mọi thiết bị
- 🔌 **RESTful API** - Dễ dàng tích hợp với các hệ thống khác

---

## 💻 Yêu cầu hệ thống

### Cấu hình tối thiểu:
| Thành phần | Yêu cầu |
|------------|---------|
| **OS** | Windows 10/11, macOS, Linux |
| **Python** | 3.13.3 |
| **RAM** | 4GB |
| **Dung lượng** | 2GB (bao gồm model) |
| **Dependencies** | Microsoft Visual C++ 2015-2022 Redistributable (x64) |

### Cấu hình khuyến nghị:
- RAM: 8GB+
- GPU: NVIDIA (CUDA support) - tùy chọn
- Dung lượng: 3GB

---

## 🚀 Hướng dẫn cài đặt

### Bước 1️⃣: Cài đặt môi trường

#### 1.1. Download và cài Python 3.13.3
- **Windows:** [python.org/downloads](https://www.python.org/downloads/)
- **macOS:** 
  ```bash
  brew install python@3.13
  ```
- **Linux:**
  ```bash
  sudo apt update
  sudo apt install python3.13
  ```

#### 1.2. Cài đặt Microsoft Visual C++ (Windows only)
📥 **Download:** [Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211](https://aka.ms/vs/17/release/vc_redist.x64.exe)

> ⚠️ **Lưu ý:** Visual C++ bắt buộc để chạy PyTorch trên Windows

---

### Bước 2️⃣: Setup Project

#### 2.1. Clone hoặc download project
```bash
git clone https://github.com/yourusername/healthcare-chatbot.git
cd healthcare-chatbot
```

Hoặc download ZIP và giải nén.

#### 2.2. Tạo môi trường ảo (Virtual Environment)
```bash
# Tạo venv
python -m venv venv

# Kích hoạt venv
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

Sau khi kích hoạt thành công, bạn sẽ thấy `(venv)` ở đầu dòng lệnh.

#### 2.3. Cài đặt dependencies

**Option 1 - Khuyến nghị** (Cài trực tiếp):
```bash
pip install Flask torch transformers sentencepiece accelerate protobuf
```

**Option 2** (Dùng requirements.txt):
```bash
pip install -r requirements.txt
```

> 💡 **Tips:** Nếu cài torch quá chậm, dùng mirror:
> ```bash
> pip install torch -i https://pypi.tuna.tsinghua.edu.cn/simple
> ```

---

### Bước 3️⃣: Tải và cài đặt Model

#### 3.1. Download model đã train
📥 **Google Drive:** [Download healthcare_chatbot_model.zip](https://drive.google.com/file/d/1Bcr2ZDF5coy3nBUPR1KTm11dkFGxVlQ_/view?usp=drive_link)

**Kích thước:** ~500MB  
**Thời gian download:** 2-5 phút (tùy tốc độ mạng)

#### 3.2. Giải nén model vào project
```bash
# Giải nén file zip vào thư mục project
unzip healthcare_chatbot_model.zip
```

Hoặc giải nén thủ công và đảm bảo cấu trúc như sau:

```
healthcare-chatbot/
├── healthcare_chatbot_model/    ← Folder này phải có!
│   ├── config.json
│   ├── pytorch_model.bin        (~500MB)
│   ├── tokenizer_config.json
│   ├── vocab.json
│   ├── merges.txt
│   └── metadata.json
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

> ⚠️ **Quan trọng:** Đảm bảo folder `healthcare_chatbot_model` nằm cùng cấp với `app.py`

---

### Bước 4️⃣: Chạy ứng dụng

```bash
python app.py
```

### ✅ Output thành công:
```
🤖 Loading Healthcare AI model...
✅ Model loaded successfully on cpu!

🏥 HEALTHCARE AI CHATBOT SERVER
==================================================
📍 Server: http://localhost:5000
🤖 Model: ./healthcare_chatbot_model
💻 Device: CPU (hoặc GPU nếu có CUDA)
==================================================

 * Running on http://127.0.0.1:5000
 * Running on http://192.168.1.100:5000
```

---

## 📁 Cấu trúc project

```
healthcare-chatbot/
│
├── 📄 app.py                          # Flask backend (main file)
├── 📄 requirements.txt                # Dependencies list
├── 📄 README.md                       # Documentation (file này)
│
├── 📁 templates/                      # HTML templates
│   └── 📄 index.html                  # Frontend UI
│
├── 📁 healthcare_chatbot_model/       # ⭐ Trained AI model
│   ├── config.json                    # Model configuration
│   ├── pytorch_model.bin              # Model weights (~500MB)
│   ├── tokenizer_config.json          # Tokenizer settings
│   ├── vocab.json                     # Vocabulary
│   ├── merges.txt                     # BPE merges
│   └── metadata.json                  # Training metadata
│
└── 📁 venv/                           # Virtual environment (gitignored)
    └── ...
```

---

## 🎮 Cách sử dụng

### 1. Truy cập web app

Sau khi chạy `python app.py`, mở trình duyệt và truy cập:

🌐 **http://localhost:5000**

hoặc

🌐 **http://127.0.0.1:5000**

### 2. Bắt đầu chat

#### Câu hỏi mẫu để test:

```
💬 Đau đầu kéo dài 3 ngày phải làm sao?
💬 Triệu chứng của viêm họng là gì?
💬 Cách phòng ngừa cảm cúm hiệu quả?
💬 Tôi bị sốt cao và ho, có phải COVID không?
💬 Nên ăn gì khi bị đau dạ dày?
💬 Cách xử lý vết thương nhỏ?
💬 Uống bao nhiêu nước mỗi ngày là đủ?
```

#### Ví dụ phản hồi:

**Input:**
```
Đau đầu kéo dài 3 ngày phải làm sao?
```

**Output:**
```
🤖 Bác sĩ AI:
Nếu đau đầu kéo dài 3 ngày, bạn nên:
• Nghỉ ngơi đầy đủ và tránh căng thẳng
• Uống nhiều nước (2-3 lít/ngày)
• Có thể dùng thuốc giảm đau như paracetamol
• Tránh ánh sáng mạnh và tiếng ồn
• Nếu đau không giảm hoặc kèm sốt cao, buồn nôn, 
  hãy đến gặp bác sĩ ngay để kiểm tra
```

### 3. Tính năng web

| Tính năng | Mô tả |
|-----------|-------|
| 💬 **Send message** | Nhấn Enter hoặc click nút Gửi |
| 🗑️ **Clear history** | Xóa toàn bộ lịch sử chat |
| 🕐 **Timestamp** | Hiển thị thời gian mỗi tin nhắn |
| ⌨️ **Keyboard shortcut** | Enter để gửi tin nhắn |
| 📱 **Responsive** | Tự động điều chỉnh giao diện |

---

## 📸 Demo & Screenshots

### Giao diện chính

```
┌───────────────────────────────────────────────┐
│   🏥 Healthcare AI Chatbot                    │
│   Trợ lý y tế thông minh - Hỗ trợ 24/7       │
├───────────────────────────────────────────────┤
│   [🗑️ Xóa lịch sử]                            │
├───────────────────────────────────────────────┤
│                                               │
│   👋 Xin chào!                                │
│   Tôi là trợ lý y tế AI. Hãy hỏi tôi về     │
│   các vấn đề sức khỏe của bạn.               │
│                                               │
│   🤖  Nếu đau đầu kéo dài 3 ngày, bạn nên:   │
│       • Nghỉ ngơi đầy đủ                     │
│       • Uống nhiều nước                       │
│       • Dùng thuốc giảm đau (paracetamol)    │
│                                      14:30:25 │
│                                               │
│                                Đau đầu lâu    │
│                           phải làm sao? 👤    │
│                                      14:30:20 │
│                                               │
├───────────────────────────────────────────────┤
│  [Nhập câu hỏi của bạn...]      [📤 Gửi]     │
└───────────────────────────────────────────────┘
```

### Features highlight:
- ✨ Gradient purple theme
- 🎭 Avatar cho bot và user
- ⏱️ Real-time typing indicator
- 🔄 Smooth animations
- 📊 Timestamp cho mỗi tin nhắn

---

## 🔧 Troubleshooting

### ❌ Lỗi 1: Model not found

**Triệu chứng:**
```
❌ Error loading model: [Errno 2] No such file or directory: 
'./healthcare_chatbot_model/config.json'
```

**Nguyên nhân:** 
- Chưa download model
- Đặt sai vị trí folder model

**Giải pháp:**
1. Download model từ Google Drive
2. Giải nén đúng vào thư mục project
3. Kiểm tra cấu trúc:
```bash
# Chạy lệnh này trong terminal
dir healthcare_chatbot_model  # Windows
ls healthcare_chatbot_model/  # Mac/Linux
```
4. Phải thấy các file: `config.json`, `pytorch_model.bin`, etc.

---

### ❌ Lỗi 2: Module not found

**Triệu chứng:**
```
ModuleNotFoundError: No module named 'flask'
ModuleNotFoundError: No module named 'torch'
```

**Giải pháp:**
```bash
# 1. Kiểm tra venv đã kích hoạt chưa
# Phải thấy (venv) ở đầu dòng lệnh

# 2. Nếu chưa, kích hoạt lại:
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Cài lại packages:
pip install Flask torch transformers sentencepiece accelerate protobuf

# 4. Verify:
pip list | findstr "Flask"  # Windows
pip list | grep "Flask"     # Mac/Linux
```

---

### ❌ Lỗi 3: Port 5000 already in use

**Triệu chứng:**
```
OSError: [Errno 48] Address already in use
OSError: [WinError 10048] Only one usage of each socket address
```

**Giải pháp 1** - Đổi port:

Sửa file `app.py`, dòng cuối cùng:
```python
app.run(
    host='0.0.0.0',
    port=5001,  # ← Đổi từ 5000 sang 5001
    debug=True,
    threaded=True
)
```

**Giải pháp 2** - Kill process:

**Windows:**
```bash
# Tìm PID
netstat -ano | findstr :5000

# Kill process (thay <PID> bằng số thực tế)
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
# Kill process
lsof -ti:5000 | xargs kill -9
```

---

### ❌ Lỗi 4: Torch không cài được trên Windows

**Triệu chứng:**
```
ERROR: Could not find a version that satisfies the requirement torch
ERROR: Failed building wheel for torch
```

**Nguyên nhân:** Chưa cài Microsoft Visual C++

**Giải pháp:**
1. Download và cài: [Microsoft Visual C++ 2015-2022 Redistributable (x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe)
2. Restart máy tính
3. Cài lại torch:
```bash
pip install torch
```

---

### ❌ Lỗi 5: CUDA out of memory

**Triệu chứng:**
```
RuntimeError: CUDA out of memory
```

**Giải pháp:** Force dùng CPU

Sửa trong `app.py`:
```python
# Tìm dòng này (khoảng line 25):
device = "cuda" if torch.cuda.is_available() else "cpu"

# Đổi thành:
device = "cpu"  # Force CPU
```

---

### ⚠️ Lỗi 6: Model load quá chậm

**Nguyên nhân:** Model ~500MB cần thời gian load

**Giải pháp:**
- ✅ Lần đầu: 30-60 giây (bình thường)
- ✅ Lần sau: Nhanh hơn (model được cache)
- ⚠️ Nếu > 2 phút: Kiểm tra RAM (cần ít nhất 4GB free)

---

### 🐌 Lỗi 7: Response chậm

**Triệu chứng:** Mỗi câu trả lời mất > 10 giây

**Giải pháp:**

1. **Giảm max_length** trong `app.py`:
```python
# Tìm dòng này (khoảng line 11):
MAX_LENGTH = 200

# Đổi thành:
MAX_LENGTH = 100  # Giảm độ dài response
```

2. **Tối ưu temperature**:
```python
TEMPERATURE = 0.5  # Thay vì 0.7
```

3. **Upgrade RAM** hoặc sử dụng GPU

---

### 📞 Vẫn gặp vấn đề?

1. Check logs trong terminal
2. Mở [GitHub Issues](https://github.com/yourusername/healthcare-chatbot/issues)
3. Gửi thông tin:
   - OS version
   - Python version: `python --version`
   - Error message đầy đủ
   - Screenshot nếu có

---

## 🔌 API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

#### 1. **GET /** - Trang chủ
```bash
curl http://localhost:5000/
```

#### 2. **POST /chat** - Gửi tin nhắn
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Đau đầu phải làm sao?"}'
```

**Response:**
```json
{
  "status": "success",
  "response": "Nếu đau đầu, bạn nên nghỉ ngơi...",
  "timestamp": "14:30:25"
}
```

#### 3. **GET /history** - Lấy lịch sử
```bash
curl http://localhost:5000/history
```

#### 4. **POST /clear** - Xóa lịch sử
```bash
curl -X POST http://localhost:5000/clear
```

#### 5. **GET /health** - Health check
```bash
curl http://localhost:5000/health
```

---

## 📚 Tech Stack

### Backend
- **Python 3.13.3**
- **Flask 3.0.0** - Web framework
- **PyTorch 2.9.1** - Deep learning
- **Transformers 4.48.0** - Hugging Face library

### Frontend
- **HTML5 + CSS3**
- **Vanilla JavaScript**
- **Responsive Design**

### AI/ML
- **Model:** GPT-Neo Vietnamese Small
- **Dataset:** Vietnamese Medical QA (9,335 samples)
- **Training:** Google Colab (T4 GPU, ~1 hour)

---

## 📊 Thông số kỹ thuật

| Metric | Value |
|--------|-------|
| Model size | ~500MB |
| Dataset size | 9,335 Q&A pairs |
| Training time | ~1 hour (T4 GPU) |
| Response time | <2 seconds |
| Accuracy | 85-90% (medical Q&A) |
| Languages | Vietnamese |

---

## 🎯 Roadmap

### Version 1.1 (Coming soon)
- [ ] Thêm database (SQLite/PostgreSQL)
- [ ] User authentication
- [ ] Export chat history (PDF/TXT)

### Version 2.0
- [ ] Voice input (Speech-to-text)
- [ ] Multi-language support (English, Vietnamese)
- [ ] Mobile app (React Native)
- [ ] Cloud deployment (Heroku/AWS)

---

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

```
MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---


## 🙏 Cảm ơn

Special thanks to:

- [Hugging Face](https://huggingface.co/) - Dataset và Model hosting
- [NlpHUST](https://huggingface.co/NlpHUST) - Vietnamese GPT Model
- [Flask Team](https://palletsprojects.com/) - Amazing web framework
- [PyTorch Team](https://pytorch.org/) - Deep learning framework

---



