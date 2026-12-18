
import os

from flask import Flask, render_template, request, redirect, url_for

from werkzeug.utils import secure_filename



app = Flask(__name__)



# Абсолютный путь до директории с main.py

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, 'cloud_storage')

ALLOWED_EXTENSIONS = {'txt'}



app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)





def allowed_file(filename):

    return "." in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS





@app.route("/")

def index():

    files = sorted([

        file for file in os.listdir(app.config['UPLOAD_FOLDER'])

        if file.endswith('.txt')

    ])

    return render_template('index.html', files=files)





@app.route('/upload', methods=['POST'])

def upload_file():

    if 'file' not in request.files:

        return redirect(request.url)



    file = request.files['file']



    if file and allowed_file(file.filename):

        filename = secure_filename(file.filename)

        if filename:

            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        return redirect(url_for('index'))



    return "Ошибка: Разрешены для загрузки только файлы .txt", 400





@app.route('/edit/<filename>', methods=['GET'])

def edit_file(filename):

    safe_name = secure_filename(filename)

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)



    try:

        with open(filepath, 'r', encoding='utf-8') as file:

            content = file.read()

    except FileNotFoundError:

        return "Файл не найден", 404

    except Exception as e:

        return f"Ошибка при чтении файла: {str(e)}", 500



    return render_template('edit.html', filename=safe_name, content=content)





@app.route('/save/<filename>', methods=['POST'])

def save_file(filename):

    safe_name = secure_filename(filename)

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)

    new_content = request.form.get('content', '')



    with open(filepath, 'w', encoding='utf-8') as file:

        file.write(new_content)



    return redirect(url_for('index'))





@app.route('/delete/<filename>')

def delete_file(filename):

    safe_name = secure_filename(filename)

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)



    if os.path.exists(filepath):

        os.remove(filepath)



    return redirect(url_for('index'))





if __name__ == "__main__":

    app.run(debug=True, host='127.0.0.1', port=5000)

