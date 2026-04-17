
print("🔥 CORRECT APP.PY IS RUNNING") 
from flask import Flask, render_template, request
import os
import torch

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load YOLOv5 model
model = torch.hub.load('ultralytics/yolov5', 'yolov5m', pretrained=True)
model.conf = 0.01   # low threshold for better detection


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/upload')
def upload():
    return  render_template('upload.html')
@app.route('/intro')
def intro():
    return render_template('intro.html')
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    print("🔥 PREDICT FUNCTION CALLED") 

    if request.method == 'GET':
        return render_template('upload.html')

    if 'file' not in request.files:
        return render_template('upload.html', prediction="No file uploaded!")

    file = request.files['file']

    if file.filename == '':
        return render_template('upload.html', prediction="No file selected!")

    # Save file
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Run YOLO
    results = model(filepath)
    print("==== YOLO DEBUG OUTPUT ====")
    print(results)
    results.print()

    # ===== DETECTION LOGIC =====
    detections = results.xyxy[0]

    print("Detections:", detections)

    if len(detections) == 0:
        prediction = "🌊 No Person Detected"

    else:
        labels = [model.names[int(x[5])] for x in detections]
        confidences = [float(x[4]) for x in detections]

        print("Labels:", labels)
        print("Confidences:", confidences)

        if 'person' in labels:
            conf = confidences[labels.index('person')]

            # 🔥 SIMULATED LOGIC
            if conf < 0.4:
                prediction = "🚨 Possible Drowning (Low Confidence)"
            elif conf < 0.7:
                prediction = "⚠️ Unstable Swimming"
            else:
                prediction = "🏊 Normal Swimming"

        else:
            prediction = "🌊 Water Scene (No Person)"

    # Save output image
    results.save(save_dir=UPLOAD_FOLDER)

    # Return to HTML
    return render_template(
        'upload.html',
        prediction=prediction,
        image_path=file.filename
    )


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

