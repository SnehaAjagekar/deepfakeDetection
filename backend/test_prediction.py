import torch
from model import load_model, DeepfakeDetector
from utils import preprocess_image, infer_transform
from PIL import Image
import numpy as np
import os

# Test model loading
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"✓ Device: {device}")

print("\n" + "="*50)
print("Testing Model Loading")
print("="*50)

if os.path.exists('best_model.pth'):
    print(f"✓ best_model.pth exists ({os.path.getsize('best_model.pth')} bytes)")
else:
    print("✗ best_model.pth NOT FOUND")

try:
    model = load_model('best_model.pth', device)
    print("✓ Model loaded successfully")
    print(f"  Model type: {type(model)}")
except Exception as e:
    print(f"✗ Model load error: {e}")
    import traceback
    traceback.print_exc()

# Create a dummy test image
print("\n" + "="*50)
print("Testing Image Preprocessing")
print("="*50)

dummy_img = Image.new('RGB', (300, 300), color='red')
dummy_path = 'test_dummy.jpg'
dummy_img.save(dummy_path)
print(f"✓ Created test image: {dummy_path}")

try:
    dummy_img_loaded = Image.open(dummy_path).convert('RGB')
    tensor = preprocess_image(dummy_img_loaded)
    print(f"✓ Preprocessing OK")
    print(f"  Tensor shape: {tensor.shape}")
    print(f"  Tensor dtype: {tensor.dtype}")
    print(f"  Tensor min/max: {tensor.min():.4f} / {tensor.max():.4f}")
except Exception as e:
    print(f"✗ Preprocessing error: {e}")
    import traceback
    traceback.print_exc()

# Test prediction
print("\n" + "="*50)
print("Testing Prediction")
print("="*50)

try:
    model.eval()
    tensor = tensor.to(device)
    with torch.no_grad():
        output = model(tensor)
    print(f"✓ Model forward pass OK")
    print(f"  Raw output: {output.item():.4f}")
    
    prob = torch.sigmoid(output).item()
    print(f"✓ Sigmoid applied")
    print(f"  Probability: {prob:.4f}")
    
    label = "FAKE" if prob > 0.5 else "REAL"
    confidence = prob if prob > 0.5 else (1 - prob)
    print(f"\n  ✓ PREDICTION: {label} ({confidence*100:.2f}%)")
    
except Exception as e:
    print(f"✗ Prediction error: {e}")
    import traceback
    traceback.print_exc()

# Cleanup
if os.path.exists(dummy_path):
    os.remove(dummy_path)
    print(f"\n✓ Cleaned up test image")
