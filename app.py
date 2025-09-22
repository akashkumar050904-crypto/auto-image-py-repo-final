from flask import Flask, render_template, request, redirect, url_for, send_file, jsonify
from werkzeug.utils import secure_filename
import os
from caption_model import generate_caption, overlay_caption_on_image
from database import insert_caption
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    uploaded_files = request.files.getlist('image')
    responses = []
    for file in uploaded_files:
        if file.filename == '':
            continue
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        caption = generate_caption(filepath)
        insert_caption(filename, caption)
        captioned_path = overlay_caption_on_image(filepath, caption)
        responses.append({"filename": filename, "caption": caption, "captioned_path": captioned_path})
    return render_template('index.html', results=responses)
print("Starting Flask server...")
app.run(debug=True)
