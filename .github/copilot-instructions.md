# Deepfake Detection - Project Instructions

This is a full-stack deepfake detection application with Flask backend and React frontend.

## Project Overview

- **Backend**: Flask + PyTorch (Python)
- **Frontend**: React + Vite (JavaScript)
- **Model**: EfficientNet-B0 binary classifier
- **API**: REST endpoint for image prediction

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows or source venv/bin/activate (macOS/Linux)
pip install -r requirements.txt
python app.py
```

Server runs on http://localhost:5000

### Frontend
```bash
cd frontend
npm install
npm run dev
```

App runs on http://localhost:5173

## Key Files

- **backend/app.py** - Flask application with /predict endpoint
- **backend/model.py** - PyTorch model loading and inference
- **backend/utils.py** - Image preprocessing utilities
- **frontend/src/App.jsx** - Main React component
- **frontend/src/index.css** - Styling

## API Endpoint

**POST** http://localhost:5000/predict

Send image via multipart/form-data with field name "image"

Response:
```json
{
  "label": "REAL" or "FAKE",
  "confidence": 95.42,
  "success": true
}
```

## Documentation

- README.md - Full project documentation
- MODEL_GUIDE.md - Model preparation guide
- frontend/README.md - Frontend specific docs

## Requirements Met

✅ Flask backend with CORS
✅ PyTorch model (EfficientNet-B0)
✅ Image preprocessing with albumentations
✅ REST API endpoint (/predict)
✅ Multipart file upload
✅ GPU/CPU support
✅ React Vite frontend
✅ Axios HTTP client
✅ Image preview
✅ Loading spinner
✅ Error handling
✅ Drag & drop upload
✅ Responsive CSS
✅ requirements.txt
✅ Complete documentation
✅ Production-ready code
