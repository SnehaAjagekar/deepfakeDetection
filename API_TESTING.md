# API Testing Guide

Complete guide for testing the Deepfake Detection API.

## Prerequisites

- Backend running on http://localhost:5000
- Python 3.8+
- curl (command line tool) or Postman

## Test Endpoints

### 1. Health Check (GET)

**Check if API is running:**

```bash
curl http://localhost:5000/
```

**Expected Response:**
```json
{
  "status": "✓ API is running",
  "service": "Deepfake Detection API",
  "version": "1.0.0",
  "device": {
    "device": "GPU (CUDA)" or "CPU",
    "device_name": "Device Name"
  }
}
```

### 2. Detailed Health Check (GET)

**Get detailed health information:**

```bash
curl http://localhost:5000/health
```

**Expected Response:**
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

### 3. Prediction - Image Upload (POST)

**Main prediction endpoint:**

```bash
curl -X POST -F "image=@/path/to/image.jpg" http://localhost:5000/predict
```

**Expected Response (REAL image):**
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

**Expected Response (FAKE image):**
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

## Error Cases

### Case 1: No file uploaded

**Request:**
```bash
curl -X POST http://localhost:5000/predict
```

**Response (400 Bad Request):**
```json
{
  "success": false,
  "error": "No image file provided. Use key 'image' in form-data"
}
```

### Case 2: Invalid file type

**Request:**
```bash
curl -X POST -F "image=@document.pdf" http://localhost:5000/predict
```

**Response (400 Bad Request):**
```json
{
  "success": false,
  "error": "Invalid file type. Allowed: jpg, jpeg, png, gif, bmp, webp, tiff"
}
```

### Case 3: File too large

**Request:**
```bash
curl -X POST -F "image=@huge-image.jpg" http://localhost:5000/predict
```

**Response (413 Payload Too Large):**
```json
{
  "success": false,
  "error": "File too large. Maximum size: 10MB"
}
```

### Case 4: Empty file

**Response (400 Bad Request):**
```json
{
  "success": false,
  "error": "File is empty"
}
```

### Case 5: Invalid endpoint

**Request:**
```bash
curl http://localhost:5000/invalid
```

**Response (404 Not Found):**
```json
{
  "success": false,
  "error": "Endpoint not found. Available: GET /, GET /health, POST /predict"
}
```

## Python Testing Script

Save as `test_api.py`:

```python
import requests
from pathlib import Path

# API Configuration
API_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    print("Testing GET /")
    response = requests.get(f"{API_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_detailed_health():
    """Test detailed health endpoint"""
    print("Testing GET /health")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_prediction(image_path):
    """Test prediction endpoint"""
    print(f"Testing POST /predict with {image_path}")
    
    if not Path(image_path).exists():
        print(f"Error: File not found: {image_path}\n")
        return
    
    with open(image_path, 'rb') as img:
        files = {'image': img}
        response = requests.post(f"{API_URL}/predict", files=files)
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_no_file():
    """Test error case: no file"""
    print("Testing POST /predict without file")
    response = requests.post(f"{API_URL}/predict")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_invalid_extension():
    """Test error case: invalid file type"""
    print("Testing POST /predict with invalid file type")
    files = {'image': ('test.pdf', b'fake pdf content', 'application/pdf')}
    response = requests.post(f"{API_URL}/predict", files=files)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("Deepfake Detection API - Test Suite")
    print("=" * 60 + "\n")
    
    # Run tests
    test_health()
    test_detailed_health()
    test_no_file()
    test_invalid_extension()
    
    # Test with actual image (if exists)
    image_path = "test_image.jpg"
    if Path(image_path).exists():
        test_prediction(image_path)
    else:
        print(f"Note: Skipping prediction test (no test image at {image_path})")
    
    print("=" * 60)
    print("Tests completed!")
    print("=" * 60)
```

**Run the test script:**

```bash
pip install requests
python test_api.py
```

## POSTMAN Testing

### Setup Postman Collection

1. **Create GET request to http://localhost:5000/**
   - Set method: GET
   - Click Send
   - Verify response has "status": "✓ API is running"

2. **Create GET request to http://localhost:5000/health**
   - Set method: GET
   - Click Send
   - Verify response has "status": "healthy"

3. **Create POST request to http://localhost:5000/predict**
   - Set method: POST
   - Go to Body tab
   - Select "form-data"
   - Add key "image" with type "file"
   - Select an image file
   - Click Send
   - Verify response has "label" and "confidence"

## Performance Testing

### Measure Response Time

```bash
curl -w "\nTime: %{time_total}s\n" -X POST -F "image=@test.jpg" http://localhost:5000/predict
```

### Load Testing with Apache Bench

```bash
# Install: sudo apt-get install apache2-utils (Linux) or brew install httpd (macOS)

# Create a test file (example.jpg must exist)
ab -n 100 -c 10 -p example.jpg -T "multipart/form-data; boundary=----" http://localhost:5000/predict
```

## Frontend Integration Testing

1. Open http://localhost:5173
2. Upload a test image
3. Click "Analyze Image"
4. Verify result appears with label and confidence
5. Check browser console for any errors

## Debugging

### Enable verbose output in Python
```bash
export FLASK_ENV=development
export FLASK_DEBUG=1
python app.py
```

### Check logs for errors
- Look at terminal output from `python app.py`
- Check browser console (F12) for frontend errors
- Check Network tab (F12) to see API calls

### Test with curl verbose
```bash
curl -v -X POST -F "image=@test.jpg" http://localhost:5000/predict
```

## Success Criteria

✅ Health endpoints return 200 status
✅ Prediction returns 200 with valid JSON
✅ Image info is included in response
✅ Confidence is between 0-100
✅ Label is either "REAL" or "FAKE"
✅ Error cases return appropriate HTTP status codes
✅ API handles large files correctly
✅ CORS headers are present
✅ Response time < 10 seconds on typical hardware

## Notes

- Ensure backend is running before testing
- Use valid image files (JPG, PNG, GIF)
- File size must be < 10MB
- CORS must be enabled for frontend to communicate
- GPU usage will significantly speed up predictions
