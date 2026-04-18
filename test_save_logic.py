"""Test the save logic directly without Flask"""
import os
import sys
from datetime import datetime
import uuid
from PIL import Image
import io

# Setup
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'backend', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

print(f"Upload folder: {UPLOAD_FOLDER}")
print(f"Exists: {os.path.exists(UPLOAD_FOLDER)}")

# Read test image
with open('test_real.png', 'rb') as f:
    image_bytes = f.read()

print(f"\nImage size: {len(image_bytes)} bytes")

# Try to save
try:
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    unique_id = str(uuid.uuid4())[:8]
    filename = f"{timestamp}_{unique_id}_test_real.png"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    
    print(f"Attempting to save to: {filepath}")
    
    with open(filepath, 'wb') as f:
        bytes_written = f.write(image_bytes)
    
    print(f"✓ Successfully saved {bytes_written} bytes")
    
    # Verify file exists
    if os.path.exists(filepath):
        print(f"✓ File verified to exist")
        size = os.path.getsize(filepath)
        print(f"✓ File size on disk: {size} bytes")
    else:
        print("✗ File does not exist after writing!")
        
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

# List files
print(f"\nFiles in uploads folder:")
for f in os.listdir(UPLOAD_FOLDER):
    if f.endswith('.png'):
        fpath = os.path.join(UPLOAD_FOLDER, f)
        size = os.path.getsize(fpath)
        print(f"  - {f} ({size} bytes)")
