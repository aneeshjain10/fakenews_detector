# 🛡️ AI FakeShield - Fake News & Deepfake Detection System

AI-powered web application jo text, image aur video mein fake news aur deepfakes detect karta hai.

---

## 🗂️ Project Structure

```
fakenews_detector/
├── app.py                  ← Main Flask application
├── requirements.txt        ← Dependencies
├── README.md
├── models/
│   ├── text_model.py       ← BERT/RoBERTa fake news classifier
│   ├── image_model.py      ← EfficientNet deepfake image detector
│   └── video_model.py      ← FaceForensics++ video analyzer
├── utils/
│   └── cross_media.py      ← CLIP-based text-image verification
├── templates/
│   └── index.html          ← Frontend UI
└── static/
    ├── uploads/            ← Uploaded files yahan save hote hain
    └── css/, js/
```

---

## ⚡ Quick Start (Demo Mode)

```bash
# 1. Virtual environment banao
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Basic dependencies install karo
pip install flask werkzeug

# 3. Project run karo
python app.py

# 4. Browser mein open karo
# http://localhost:5000
```

---

## 🤖 Full AI Mode Setup

```bash
# Step 1: PyTorch install karo (CPU version)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# Step 2: HuggingFace Transformers
pip install transformers

# Step 3: Computer Vision
pip install opencv-python Pillow

# Step 4: Face Detection (requires cmake)
pip install cmake
pip install face-recognition

# Step 5: Baaki sab
pip install -r requirements.txt
```

---

## 🧠 AI Models Used

### 1. Text / Fake News Detection
- **Model**: `hamzab/roberta-fake-news-classifier` (HuggingFace)
- **Alternative**: `facebook/bart-large-mnli` (zero-shot)
- **Datasets**: LIAR, FakeNewsNet, ISOT

```python
# text_model.py mein ye uncomment karo:
from transformers import AutoTokenizer, AutoModelForSequenceClassification
tokenizer = AutoTokenizer.from_pretrained('hamzab/roberta-fake-news-classifier')
model = AutoModelForSequenceClassification.from_pretrained('hamzab/roberta-fake-news-classifier')
```

### 2. Image Deepfake Detection
- **Model**: EfficientNet-B4 (FaceForensics++ trained)
- **Datasets**: FaceForensics++, DFDC, Celeb-DF

```bash
pip install efficientnet-pytorch
```

### 3. Video Deepfake Detection
- **Approach**: Frame extraction → Face detection → Per-frame classification
- **Model**: FaceForensics++ pretrained weights
- **Extra checks**: Lip-sync analysis, temporal consistency

### 4. Cross-Media Verification
- **Model**: OpenAI CLIP (text-image similarity)
- **API**: Google Vision API (reverse image search)

```bash
pip install git+https://github.com/openai/CLIP.git
```

---

## 📡 API Endpoints

```
POST /analyze/text          → Text/News analyze karo
POST /analyze/image         → Image deepfake check karo
POST /analyze/video         → Video deepfake check karo
POST /analyze/cross-media   → Text + Image cross verify karo
```

### Example API Call:
```python
import requests

# Text Analysis
response = requests.post('http://localhost:5000/analyze/text',
    json={'text': 'Paste your news article here...'})

print(response.json())
# Output:
# {
#   "verdict": "LIKELY REAL",
#   "fake_probability": "23.5%",
#   "credibility_score": 78,
#   "flags": ["✅ Credible source"]
# }
```

---

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production (Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

---

## 📊 Datasets for Training

| Type | Dataset | Link |
|------|---------|------|
| Fake News | LIAR Dataset | https://huggingface.co/datasets/liar |
| Fake News | FakeNewsNet | GitHub |
| Deepfake Image | FaceForensics++ | Request on GitHub |
| Deepfake Video | DFDC (Facebook) | Kaggle |
| Deepfake Video | Celeb-DF | GitHub |

---

## 🔧 Environment Variables

```env
# .env file banao
FLASK_SECRET_KEY=your-secret-key-here
NEWS_API_KEY=your-newsapi-key         # newsapi.org
GOOGLE_API_KEY=your-google-key        # Google Vision API
SERPAPI_KEY=your-serpapi-key          # Reverse image search
```

---

## 📈 Future Improvements

- [ ] User authentication add karo
- [ ] Database integration (SQLAlchemy)
- [ ] Batch analysis feature
- [ ] API rate limiting
- [ ] Model fine-tuning on Indian news
- [ ] Hindi language support
- [ ] Browser extension

---

## 👨‍💻 Tech Stack

- **Backend**: Flask (Python)
- **AI/ML**: PyTorch, HuggingFace Transformers
- **CV**: OpenCV, EfficientNet
- **NLP**: RoBERTa, BERT
- **Frontend**: HTML5, Bootstrap 5, Vanilla JS
- **Database**: SQLite (can upgrade to PostgreSQL)
