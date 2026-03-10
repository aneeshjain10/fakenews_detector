from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
from models.text_model import analyze_text
from models.image_model import analyze_image
from models.video_model import analyze_video
from utils.cross_media import cross_media_check

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max

ALLOWED_IMAGE = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
ALLOWED_VIDEO = {'mp4', 'avi', 'mov', 'mkv'}

def allowed_file(filename, allowed_set):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_set

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze/text', methods=['POST'])
def analyze_text_route():
    data = request.get_json()
    text = data.get('text', '')
    url = data.get('url', '')

    if not text and not url:
        return jsonify({'error': 'Text ya URL dena zaroori hai'}), 400

    result = analyze_text(text=text, url=url)
    return jsonify(result)

@app.route('/analyze/image', methods=['POST'])
def analyze_image_route():
    if 'file' not in request.files:
        return jsonify({'error': 'Koi file nahi mili'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'File select nahi ki'}), 400

    if file and allowed_file(file.filename, ALLOWED_IMAGE):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        result = analyze_image(filepath)
        return jsonify(result)

    return jsonify({'error': 'Invalid file format'}), 400

@app.route('/analyze/video', methods=['POST'])
def analyze_video_route():
    if 'file' not in request.files:
        return jsonify({'error': 'Koi file nahi mili'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'File select nahi ki'}), 400

    if file and allowed_file(file.filename, ALLOWED_VIDEO):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        result = analyze_video(filepath)
        return jsonify(result)

    return jsonify({'error': 'Invalid file format'}), 400

@app.route('/analyze/cross-media', methods=['POST'])
def cross_media_route():
    data = request.get_json()
    text = data.get('text', '')
    image_url = data.get('image_url', '')

    if not text or not image_url:
        return jsonify({'error': 'Text aur Image URL dono zaroori hain'}), 400

    result = cross_media_check(text=text, image_url=image_url)
    return jsonify(result)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True, port=5000)
