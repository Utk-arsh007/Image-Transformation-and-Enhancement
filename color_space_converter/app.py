from flask import Flask, render_template, request, redirect, url_for
import cv2
import numpy as np
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

def save_image(img, name):
    path = os.path.join(RESULT_FOLDER, name)
    cv2.imwrite(path, img)
    return path

def cartoonify_image(img_rgb):
    # Edge-aware smoothing with bilateral filters
    img_color = img_rgb.copy()
    for _ in range(7):
        img_color = cv2.bilateralFilter(img_color, 15, 30, 15)

    # Convert to grayscale and reduce noise
    img_gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)
    img_blur = cv2.medianBlur(img_gray, 7)

    # Adaptive threshold to get edges
    img_edge = cv2.adaptiveThreshold(
        img_blur, 240, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 3, 2
    )

    # Combine color image with edge mask
    img_edge_color = cv2.cvtColor(img_edge, cv2.COLOR_GRAY2BGR)
    cartoon = cv2.bitwise_and(img_color, img_edge_color)

    # Pixelate the cartoon image
    height, width = cartoon.shape[:2]
    small_w, small_h = (100, 100)
    temp = cv2.resize(cartoon, (small_w, small_h), interpolation=cv2.INTER_LINEAR)
    pixelated = cv2.resize(temp, (width, height), interpolation=cv2.INTER_NEAREST)

    return cartoon, pixelated

def restore_old_photo_image(img_bgr):
    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

    # Step 2: Denoise color image
    denoised = cv2.fastNlMeansDenoisingColored(img_rgb, None, 10, 10, 7, 21)

    # Step 3: LAB for lighting improvement
    lab = cv2.cvtColor(denoised, cv2.COLOR_RGB2LAB)
    l, a, b = cv2.split(lab)

    # Step 4: CLAHE on L channel
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    cl = clahe.apply(l)
    merged_lab = cv2.merge((cl, a, b))
    enhanced = cv2.cvtColor(merged_lab, cv2.COLOR_LAB2RGB)

    # Step 5: Sharpen
    gaussian = cv2.GaussianBlur(enhanced, (0, 0), 3)
    sharpened = cv2.addWeighted(enhanced, 1.5, gaussian, -0.5, 0)

    # Step 6: Slight color correction (HSV)
    hsv = cv2.cvtColor(sharpened, cv2.COLOR_RGB2HSV)
    h, s, v = cv2.split(hsv)
    s = cv2.add(s, 15)
    v = cv2.add(v, 10)
    final_hsv = cv2.merge((h, s, v))
    final_rgb = cv2.cvtColor(final_hsv, cv2.COLOR_HSV2RGB)

    # Convert back to BGR for saving/display consistency
    final_bgr = cv2.cvtColor(final_rgb, cv2.COLOR_RGB2BGR)
    return final_bgr

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        op = request.form.get('op', 'convert')
        if 'image' not in request.files:
            return render_template('index.html', error="No image uploaded.")

        file = request.files['image']
        if file.filename == '':
            return render_template('index.html', error="No selected file.")

        # Save original image
        filename = datetime.now().strftime("%Y%m%d%H%M%S") + "_" + file.filename
        upload_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(upload_path)

        # Read image
        img = cv2.imread(upload_path)
        if img is None:
            return render_template('index.html', error="Invalid image file.")

        if op == 'cartoonify':
            cartoon_img, pixelated_img = cartoonify_image(img)
            cartoon_paths = {
                "original": save_image(img, "original_" + filename),
                "cartoon": save_image(cartoon_img, "cartoon_" + filename),
                "pixelated": save_image(pixelated_img, "pixelated_" + filename),
            }
            return render_template('index.html', cartoon_paths=cartoon_paths)
        elif op == 'restore':
            restored = restore_old_photo_image(img)
            restore_paths = {
                "original": save_image(img, "original_" + filename),
                "restored": save_image(restored, "restored_" + filename),
            }
            return render_template('index.html', restore_paths=restore_paths)
        else:
            # Perform color space conversions
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
            lab = cv2.cvtColor(img, cv2.COLOR_BGR2Lab)

            # Convert HSV, LAB back to BGR for display
            hsv_bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
            lab_bgr = cv2.cvtColor(lab, cv2.COLOR_Lab2BGR)

            # Convert to CMYK manually
            img_float = img.astype(float) / 255
            K = 1 - np.max(img_float, axis=2)
            C = (1 - img_float[..., 2] - K) / (1 - K + 1e-6)
            M = (1 - img_float[..., 1] - K) / (1 - K + 1e-6)
            Y = (1 - img_float[..., 0] - K) / (1 - K + 1e-6)
            cmyk = (np.dstack((C, M, Y, K)) * 255).astype(np.uint8)
            cmyk_bgr = cv2.merge((255 - cmyk[..., 2], 255 - cmyk[..., 1], 255 - cmyk[..., 0]))

            # Save results
            paths = {
                "original": save_image(img, "original_" + filename),
                "gray": save_image(gray, "gray_" + filename),
                "hsv": save_image(hsv_bgr, "hsv_" + filename),
                "lab": save_image(lab_bgr, "lab_" + filename),
                "cmyk": save_image(cmyk_bgr, "cmyk_" + filename)
            }

            return render_template('index.html', paths=paths)

    return render_template('index.html')
    
# Backward-compatibility: handle old clients posting to /cartoonify
@app.route('/cartoonify', methods=['POST'])
def cartoonify_compat():
    if 'image' not in request.files:
        return render_template('index.html', error="No image uploaded.")

    file = request.files['image']
    if file.filename == '':
        return render_template('index.html', error="No selected file.")

    filename = datetime.now().strftime("%Y%m%d%H%M%S") + "_" + file.filename
    upload_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(upload_path)

    img = cv2.imread(upload_path)
    if img is None:
        return render_template('index.html', error="Invalid image file.")

    cartoon_img, pixelated_img = cartoonify_image(img)
    cartoon_paths = {
        "original": save_image(img, "original_" + filename),
        "cartoon": save_image(cartoon_img, "cartoon_" + filename),
        "pixelated": save_image(pixelated_img, "pixelated_" + filename),
    }
    return render_template('index.html', cartoon_paths=cartoon_paths)

if __name__ == "__main__":
    app.run(debug=True)
