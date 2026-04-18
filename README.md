# 🔍 Deepfake Detection Web Application

A full-stack web application for detecting deepfakes using Deep Learning. Built with **React + Vite** frontend and **Flask + PyTorch** backend.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0-red)
![React](https://img.shields.io/badge/React-18.2-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## 🚀 Features

### Frontend
- **React + Vite** - Fast, modern frontend framework
- **Drag & Drop Upload** - Easy image selection with drag-and-drop support
- **Image Preview** - View image before submission
- **Real-time Results** - Get instant deepfake detection with confidence score
- **Responsive UI** - Works on desktop, tablet, and mobile
- **Error Handling** - User-friendly error messages
- **Loading Indicator** - Animated spinner during processing

### Backend
- **Flask REST API** - RESTful backend API endpoints
- **PyTorch Model** - EfficientNet-B0 for image classification
- **GPU Support** - Automatic GPU detection and usage (CUDA if available)
- **CORS Enabled** - Cross-origin requests from frontend
- **Image Preprocessing** - Automated image resizing and normalization
- **Error Handling** - Comprehensive error handling and validation

## 📋 Project Structure

```
project/
│
├── backend/
│   ├── app.py              # Flask application and API routes
│   ├── model.py            # PyTorch model loading and inference
│   ├── utils.py            # Image preprocessing utilities
│   ├── requirements.txt     # Python dependencies
│   └── best_model.pth      # Pre-trained model (needs to be added)
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── main.jsx        # React entry point
│   │   └── index.css       # Styling
│   ├── public/
│   ├── index.html          # HTML template
│   ├── package.json        # Frontend dependencies
│   ├── vite.config.js      # Vite configuration
│   └── README.md           # Frontend documentation
│
├── README.md               # This file
└── .gitignore             # Git ignore file

```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- pip (Python package manager)
- npm (Node package manager)

### Backend Setup

#### 1. Create Python Virtual Environment

```bash
cd backend
python -m venv venv
```

**Activate virtual environment:**

- Windows:
  ```bash
  venv\Scripts\activate
  ```
- macOS/Linux:
  ```bash
  source venv/bin/activate
  ```

#### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

#### 3. Prepare Model File

The backend expects a file named `best_model.pth` in the `backend/` directory.

- **Option A: Download Pre-trained Model**
  - Obtain a pre-trained EfficientNet-B0 model for deepfake detection
  - Place it in the `backend/` folder as `best_model.pth`

- **Option B: Use Random Initialization**
  - If no model file is available, the application will use a randomly initialized EfficientNet-B0
  - This is suitable for testing the API without predictions

#### 4. Run Backend Server

```bash
python app.py
```

Expected output:
```
============================================================
🚀 Starting Deepfake Detection API
============================================================
✓ GPU Available: NVIDIA GeForce RTX 3090 (if GPU available)

📍 Server running on http://localhost:5000
📍 Health check: http://localhost:5000/health
📍 API endpoint: POST http://localhost:5000/predict

============================================================
```

### Frontend Setup

#### 1. Navigate to Frontend Directory

```bash
cd frontend
```

#### 2. Install Node Dependencies

```bash
npm install
```

#### 3. Run Development Server

```bash
npm run dev
```

The application will be available at `http://localhost:5173`

## 🔗 API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

#### 1. Health Check
**GET** `/`

Returns API status and device information.

**Response:**
```json
{
  "status": "✓ API is running",
  "service": "Deepfake Detection API",
  "version": "1.0.0",
  "device": {
    "device": "GPU (CUDA)",
    "device_name": "NVIDIA GeForce RTX 3090"
  }
}
```

#### 2. Detailed Health Check
**GET** `/health`

Returns detailed health status with model information.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "device_info": {
    "device": "GPU (CUDA)",
    "device_name": "NVIDIA GeForce RTX 3090"
  },
  "timestamp": "2024-04-15T10:30:00.000000"
}
```

#### 3. Prediction (Main Endpoint)
**POST** `/predict`

Accepts an image file and returns prediction.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Field name: `image`
- Supported formats: JPG, JPEG, PNG, GIF, BMP, WEBP, TIFF
- Max file size: 10MB

**cURL Example:**
```bash
curl -X POST -F "image=@photo.jpg" http://localhost:5000/predict
```

**Response (Success):**
```json
{
  "label": "REAL",
  "confidence": 95.42,
  "success": true,
  "image_info": {
    "size": [1920, 1080],
    "mode": "RGB",
    "format": "JPEG"
  }
}
```

**Response (Fake Image):**
```json
{
  "label": "FAKE",
  "confidence": 87.63,
  "success": true,
  "image_info": {
    "size": [1024, 768],
    "mode": "RGB",
    "format": "JPEG"
  }
}
```

**Response (Error):**
```json
{
  "success": false,
  "error": "File too large. Maximum size: 10MB"
}
```

## 🖼️ Frontend Usage

1. **Open** `http://localhost:5173` in your browser
2. **Upload Image** by:
   - Clicking the upload area, OR
   - Dragging and dropping an image
3. **Preview** the selected image
4. **Click** "🚀 Analyze Image" button
5. **View Results** showing:
   - Label: "REAL" or "FAKE"
   - Confidence Score: 0-100%
   - Image Information: Size, format, mode

## 🔧 Configuration

### Backend Configuration

Edit `backend/app.py` to change:
- **Host**: Change `0.0.0.0` to `localhost` for local-only access
- **Port**: Change `5000` to another port number
- **Debug Mode**: Set `debug=False` for production

### Frontend Configuration

Edit `frontend/src/App.jsx` to change:
- **API URL**: Update `API_URL` variable to match backend URL

```javascript
const API_URL = "http://localhost:5000/predict";
```

## 📦 Dependencies

### Backend
- **Flask** - Web framework
- **Flask-CORS** - Cross-Origin Resource Sharing
- **PyTorch** - Deep learning framework
- **timm** - PyTorch Image Models library
- **Pillow** - Image processing
- **albumentations** - Image transformations
- **NumPy** - Numerical computing

### Frontend
- **React** - UI framework
- **Vite** - Build tool and dev server
- **Axios** - HTTP client

## 🚀 Deployment

### Backend Deployment (Production)

1. Set `debug=False` in `app.py`
2. Use production WSGI server (Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

### Frontend Deployment (Production)

1. Build the frontend:
   ```bash
   npm run build
   ```
2. Deploy the `dist/` folder to:
   - Vercel
   - Netlify
   - AWS S3 + CloudFront
   - Your own web server

## 📝 Model Information

- **Architecture**: EfficientNet-B0
- **Task**: Binary Classification (REAL vs FAKE)
- **Input Size**: 224×224 pixels
- **Preprocessing**: ImageNet normalization
- **Framework**: PyTorch with timm
- **GPU**: CUDA enabled (if available)

## 🔐 Privacy & Security

- ✅ Images are processed server-side only
- ✅ No images are stored permanently
- ✅ Temporary files deleted after processing
- ✅ CORS properly configured
- ⚠️ For production, use HTTPS and validate API keys

## 🐛 Troubleshooting

### "Cannot connect to server" Error
- Ensure backend is running: `python app.py`
- Check backend is on `http://localhost:5000`
- Check CORS is enabled in `app.py`

### "File too large" Error
- File size exceeds 10MB limit
- Compress the image before uploading

### "GPU not available" Warning
- GPU (CUDA) is optional
- Application works fine on CPU (slower)
- To use GPU, install CUDA-compatible PyTorch

### Model Not Loading
- Ensure `best_model.pth` is in the `backend/` folder
- If file missing, a random model will be initialized
- The model structure is automatically created by timm

### Module Not Found Errors
- Backend: Run `pip install -r requirements.txt`
- Frontend: Run `npm install`


## 📄 License

This project is licensed under the MIT License. See LICENSE file for details.

## ✨ Features Breakdown

### ✅ Implemented
- Full-stack architecture (Frontend + Backend)
- Image upload with drag-and-drop
- PyTorch model inference
- GPU support
- CORS handling
- Error handling and validation
- Responsive UI
- Real-time predictions
- Confidence visualization
- Image information display
- Health check endpoint

### 🎯 Optional Enhancements
- User authentication
- Prediction history
- Batch image processing
- WebSocket for real-time updates
- Database for storing results
- Admin dashboard
- Advanced analytics

## 🤝 Contributing

Feel free to fork, modify, and submit pull requests!

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review API documentation
3. Check console logs for errors

---

**Built with ❤️ using React, PyTorch, and Flask**

Last Updated: April 2024
