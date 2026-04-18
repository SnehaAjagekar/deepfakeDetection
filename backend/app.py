import os
import io
import uuid
import torch
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
from datetime import datetime

# Import your local files (Ensure these exist!)
from model import load_model, DeepfakeDetector
from utils import preprocess_image, predict_image

app = Flask(__name__)
CORS(app)

# --- DIRECTORY SETUP ---
# This ensures the folder is created where the script lives
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
    print(f"Created directory: {UPLOAD_FOLDER}")

# --- MODEL SETUP ---
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
MODEL_PATH = os.path.join(BASE_DIR, "best_model_combined.pth")

try:
    if os.path.exists(MODEL_PATH):
        model = load_model(MODEL_PATH, device)
        print("✓ Model loaded successfully")
    else:
        model = DeepfakeDetector().to(device)
        print("⚠ Warning: best_model.pth not found. Using random weights.")
    model.eval()
except Exception as e:
    print(f"Model Error: {e}")
    model = None

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({"error": "No image part in the request"}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    try:
        # 1. Save the file immediately to verify upload
        unique_name = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}_{file.filename}"
        filepath = os.path.join(UPLOAD_FOLDER, unique_name)
        
        # Save original file
        file.save(filepath)
        print(f"File saved to: {filepath}")

        # 2. Re-open for Model Processing
        # We open the saved file to ensure we aren't dealing with a closed stream
        with open(filepath, 'rb') as f:
            img_bytes = f.read()
            image = Image.open(io.BytesIO(img_bytes)).convert('RGB')

        # 3. Prediction logic
        if model:
            tensor = preprocess_image(image)
            result = predict_image(model, tensor, device, image=image)
            result["filename"] = unique_name
            return jsonify(result)
        else:
            return jsonify({"error": "Model not initialized"}), 500

    except Exception as e:
        print(f"Processing Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print(f"Server starting. Uploads will be at: {UPLOAD_FOLDER}")
    app.run(debug=True, port=5000)