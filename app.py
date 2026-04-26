from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import base64
import io
from PIL import Image

app = Flask(__name__)
CORS(app)

def decode_image(base64_string):
    """Decode base64 image to numpy array."""
    if ',' in base64_string:
        base64_string = base64_string.split(',')[1]
    img_bytes = base64.b64decode(base64_string)
    img_array = np.frombuffer(img_bytes, dtype=np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    return img

def encode_image(img):
    """Encode numpy array to base64 string."""
    _, buffer = cv2.imencode('.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 95])
    base64_string = base64.b64encode(buffer).decode('utf-8')
    return f"data:image/jpeg;base64,{base64_string}"

def denoise_image(img, strength='medium'):
    """
    Apply noise reduction using multiple techniques.
    
    Techniques used:
    1. Non-local Means Denoising (best for preserving edges)
    2. Bilateral Filter (preserves edges while smoothing)
    3. Gaussian Blur (for heavy noise)
    """
    strength_params = {
        'light':  {'h': 5,  'templateWindowSize': 7,  'searchWindowSize': 21, 'd': 5,  'sigmaColor': 50,  'sigmaSpace': 50},
        'medium': {'h': 10, 'templateWindowSize': 7,  'searchWindowSize': 21, 'd': 9,  'sigmaColor': 75,  'sigmaSpace': 75},
        'heavy':  {'h': 15, 'templateWindowSize': 7,  'searchWindowSize': 21, 'd': 15, 'sigmaColor': 100, 'sigmaSpace': 100},
    }
    
    params = strength_params.get(strength, strength_params['medium'])
    
    # Step 1: Non-local Means Denoising (color-aware)
    denoised = cv2.fastNlMeansDenoisingColored(
        img,
        None,
        h=params['h'],
        hColor=params['h'],
        templateWindowSize=params['templateWindowSize'],
        searchWindowSize=params['searchWindowSize']
    )
    
    # Step 2: Bilateral filter to further smooth while preserving edges
    denoised = cv2.bilateralFilter(
        denoised,
        d=params['d'],
        sigmaColor=params['sigmaColor'],
        sigmaSpace=params['sigmaSpace']
    )
    
    # Step 3: Sharpen edges that may have softened
    kernel = np.array([[0, -0.5, 0],
                       [-0.5, 3, -0.5],
                       [0, -0.5, 0]])
    sharpened = cv2.filter2D(denoised, -1, kernel)
    
    # Blend: 70% denoised + 30% sharpened for natural look
    result = cv2.addWeighted(denoised, 0.7, sharpened, 0.3, 0)
    
    return result

@app.route('/denoise', methods=['POST'])
def denoise():
    try:
        data = request.get_json()
        
        if not data or 'image' not in data:
            return jsonify({'error': 'No image provided'}), 400
        
        strength = data.get('strength', 'medium')
        
        # Decode input image
        img = decode_image(data['image'])
        
        if img is None:
            return jsonify({'error': 'Invalid image format'}), 400
        
        # Process the image
        denoised_img = denoise_image(img, strength)
        
        # Encode result
        result_base64 = encode_image(denoised_img)
        
        return jsonify({
            'success': True,
            'image': result_base64,
            'original_size': f"{img.shape[1]}x{img.shape[0]}",
            'message': 'Image denoised successfully'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running', 'service': 'Image Denoiser API'})

if __name__ == '__main__':
    print("🚀 Image Denoiser Backend running on http://localhost:5000")
    app.run(debug=True, port=5000)
