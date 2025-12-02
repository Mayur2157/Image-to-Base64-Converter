'''
Application: Image Base64 Converter

Description: A Flask web application that allows users to upload images and convert them to base64 strings, as well as decode base64 strings back to images.

Dependencies:
- Flask
- Pillow

Developer: Shreyas B - 31371
'''

from flask import Flask, request, render_template, jsonify
import base64
from io import BytesIO
from PIL import Image
import os

app = Flask(__name__)

# Configure upload folder and allowed extensions
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_image():

    # Check if the post request has the file part
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    # Get the uploaded file
    file = request.files['file']
    
    # If no file is selected
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Validate and process the file
    if file and allowed_file(file.filename):
        try:
            # Read and process the image
            img = Image.open(file)
            
            # Convert to base64
            buffered = BytesIO()
            img.save(buffered, format=img.format)
            img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
            
            # Add appropriate data URI prefix
            # mime_type = f'image/{img.format.lower()}'
            # base64_string = f'data:{mime_type};base64,{img_str}'

            # For simplicity, returning just the base64 string without data URI prefix
            base64_string = img_str
            
            # Return the base64 string and original filename
            return jsonify({
                'base64_string': base64_string,
                'filename': file.filename
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'Invalid file format'}), 400

@app.route('/decode', methods=['POST'])
def decode_image():

    # Get base64 string from request
    data = request.get_json()

    # Validate input
    if not data or 'base64_string' not in data:
        return jsonify({'error': 'No base64 string provided'}), 400

    # Extract base64 string from input
    base64_string = data['base64_string']
    
    try:
        # Remove data URI prefix if present
        if ';base64,' in base64_string:
            base64_string = base64_string.split(';base64,')[1]
        
        # Decode base64 to image
        img_data = base64.b64decode(base64_string)
        img = Image.open(BytesIO(img_data))
        
        # Save temporarily to get format and convert back to base64 for preview
        buffered = BytesIO()
        img_format = img.format if img.format else 'PNG'
        img.save(buffered, format=img_format)
        img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
        
        mime_type = f'image/{img_format.lower()}'
        base64_output = f'data:{mime_type};base64,{img_str}'
        
        return jsonify({
            'base64_string': base64_output,
            'format': img_format
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5055)