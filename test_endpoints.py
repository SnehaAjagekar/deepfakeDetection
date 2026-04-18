import requests
import os
import time

print('Waiting for server...')
time.sleep(1)

print('\nTesting /test-predict endpoint...')
with open('test_real.png', 'rb') as f:
    r = requests.post('http://localhost:5000/test-predict', files={'image': f})
    print(f'Response: {r.json()}')

# Check if test file was created
time.sleep(0.5)
if os.path.exists('backend/test_endpoint.txt'):
    with open('backend/test_endpoint.txt', 'r') as f:
        print('\n=== test_endpoint.txt ===')
        print(f.read())
else:
    print('\ntest_endpoint.txt NOT created')

print('\nNow testing /predict endpoint...')
with open('test_fake.png', 'rb') as f:
    r = requests.post('http://localhost:5000/predict', files={'image': f})
    print(f'Response status: {r.status_code}')

# Check debug log
time.sleep(0.5)
debug_log = 'backend/uploads/debug.log'
if os.path.exists(debug_log):
    with open(debug_log, 'r') as f:
        print('\n=== debug.log ===')
        print(f.read())
else:
    print('\ndebug.log NOT created')

# Check uploads
uploads = 'backend/uploads'
files = [f for f in os.listdir(uploads) if f.endswith('.png')]
print(f'\nImage files in uploads: {len(files)}')
