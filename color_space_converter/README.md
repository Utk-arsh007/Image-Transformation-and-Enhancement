# 🖼️ Image Transformation and Enhancement

A powerful Flask web application that provides various image transformation and enhancement features including color space conversion, cartoonification, and photo restoration.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![OpenCV](https://img.shields.io/badge/OpenCV-4.10%2B-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

### 1. **Color Space Conversion**
Convert images to multiple color spaces:
- **Grayscale**: Convert color images to grayscale
- **HSV**: Hue, Saturation, Value color space
- **LAB**: Perceptual color space
- **CMYK**: Cyan, Magenta, Yellow, Key (Black) color space

### 2. **Image Cartoonification**
Transform images into cartoon-style artwork:
- Edge-aware smoothing with bilateral filters
- Adaptive thresholding for edge detection
- Pixelated cartoon effect option

### 3. **Photo Restoration**
Restore old and damaged photos:
- Advanced denoising using Non-Local Means algorithm
- Contrast enhancement with CLAHE (Contrast Limited Adaptive Histogram Equalization)
- Image sharpening
- Color correction and saturation enhancement

## 🚀 Installation

### Prerequisites
- Python 3.11 or 3.12 (recommended)
- pip package manager

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/Utk-arsh007/Image-Transformation-and-Enhancement.git
cd Image-Transformation-and-Enhancement/color_space_converter
```

2. **Create a virtual environment**
```bash
# Windows
python -m venv .venv

# Linux/Mac
python3 -m venv .venv
```

3. **Activate the virtual environment**
```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate.bat

# Linux/Mac
source .venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📖 Usage

1. **Start the Flask application**
```bash
python app.py
```

2. **Open your browser**
Navigate to `http://127.0.0.1:5000/`

3. **Upload an image**
   - Drag and drop an image or click to browse
   - Select an operation:
     - **Color Space Converter**: View image in different color spaces
     - **Cartoonify**: Transform image into cartoon style
     - **Restore Old Photo**: Enhance and restore old photos

4. **View results**
   - Results are displayed side-by-side for comparison
   - Click on any image to open it in a new tab

## 📁 Project Structure

```
color_space_converter/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
├── README.md              # Project documentation
├── templates/
│   └── index.html         # Web interface template
└── static/
    ├── uploads/           # User uploaded images (gitignored)
    └── results/           # Processed images (gitignored)
```

## 🛠️ Technologies Used

- **Flask 3.0+**: Web framework for building the application
- **OpenCV 4.10+**: Image processing and computer vision
- **NumPy 2.0+**: Numerical operations and array handling
- **HTML/CSS/JavaScript**: Frontend user interface
- **Bootstrap-inspired styling**: Modern, responsive UI

## 🔧 Technical Details

### Color Space Conversion
- Uses OpenCV's built-in color space conversion functions
- Supports BGR, Grayscale, HSV, LAB, and CMYK
- Manual CMYK conversion implementation for accurate results

### Cartoonification Algorithm
1. Apply bilateral filter (7 iterations) for edge-aware smoothing
2. Convert to grayscale and apply median blur for noise reduction
3. Adaptive thresholding for edge detection
4. Combine color image with edge mask
5. Optional pixelation effect

### Photo Restoration Pipeline
1. **Denoising**: Fast Non-Local Means Denoising for color images
2. **Lighting Enhancement**: LAB color space conversion with CLAHE on L channel
3. **Sharpening**: Gaussian blur-based unsharp masking
4. **Color Correction**: HSV color space adjustments for saturation and brightness

## 📝 API Endpoints

- `GET /`: Main page with upload form
- `POST /`: Process image based on operation type
- `POST /cartoonify`: Backward compatibility endpoint for cartoonification

## 🎨 Features in Detail

### User Interface
- Modern, dark-themed design
- Drag-and-drop file upload
- Responsive layout for mobile and desktop
- Real-time loading indicators
- Image preview and comparison

### Image Processing
- Supports common image formats (JPG, PNG, etc.)
- Automatic timestamp-based file naming
- Preserves original image quality
- Efficient processing algorithms

## 🔒 Security Notes

- User uploads are stored locally in `static/uploads/`
- Generated results are stored in `static/results/`
- Both directories are excluded from version control via `.gitignore`
- No user data is transmitted externally

## 🐛 Troubleshooting

### Python Version Issues
If you encounter NumPy import errors, ensure you're using Python 3.11 or 3.12:
```bash
python --version
```

### OpenCV Installation Issues
If OpenCV fails to install:
```bash
pip install --upgrade pip
pip install opencv-python-headless
```

### Port Already in Use
If port 5000 is busy, modify `app.py`:
```python
app.run(debug=True, port=5001)
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Utkarsh**
- GitHub: [@Utk-arsh007](https://github.com/Utk-arsh007)

## 🙏 Acknowledgments

- OpenCV community for excellent image processing tools
- Flask team for the lightweight web framework
- All contributors who help improve this project

## 📊 Future Enhancements

- [ ] Batch image processing
- [ ] More filter options
- [ ] Image download functionality
- [ ] API endpoints for programmatic access
- [ ] User authentication and image history
- [ ] Cloud storage integration

---

⭐ If you find this project helpful, please consider giving it a star on GitHub!

