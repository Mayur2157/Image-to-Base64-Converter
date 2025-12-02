# Image to Base64 Converter

A Flask web application that allows users to convert images to base64 strings and decode base64 strings back to images.

## Features

- **Image to Base64**: Upload any image file (PNG, JPG, JPEG, GIF) and convert it to a base64 encoded string
- **Base64 to Image**: Paste a base64 string and decode it back to view the image
- **Preview**: See previews of both original and converted images
- **Copy to Clipboard**: Easily copy the generated base64 string to your clipboard

## Technologies Used

- **Backend**: Python, Flask
- **Image Processing**: Pillow (PIL)
- **Frontend**: HTML, Tailwind CSS, JavaScript
- **File Handling**: Python standard libraries (base64, io, os)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd image-to-base64-converter
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5055
   ```

3. Use the interface to:
   - Convert images to base64 by uploading an image file
   - Convert base64 strings to images by pasting the base64 code

## API Endpoints

- `GET /` - Serve the main web page
- `POST /convert` - Convert uploaded image to base64 string
- `POST /decode` - Decode base64 string to image

## File Structure

```
.
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── templates/
│   └── index.html      # Frontend interface
└── uploads/            # Directory for uploaded files (created automatically)
```

## How It Works

### Image to Base64 Conversion
1. User uploads an image file through the web interface
2. The Flask backend receives the file and processes it with Pillow
3. The image is converted to bytes and then encoded to base64
4. The base64 string is returned to the frontend for display

### Base64 to Image Conversion
1. User pastes a base64 string into the decoder section
2. The string is sent to the Flask backend
3. The base64 string is decoded back to image bytes
4. The image is reconstructed and returned for preview

## Supported Formats

- PNG
- JPG/JPEG
- GIF

## Developer

Shreyas B - 31371

## License

This project is open source and available under the MIT License.