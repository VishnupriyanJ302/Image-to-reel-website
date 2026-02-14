from flask import Flask, render_template, request
import uuid     #THIS CREATES EVERY TIME DIFFERENT UIDS
import os

from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'user_uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs("static/reel", exist_ok=True)



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    myuid = uuid.uuid1()

    if request.method == "POST":
        rec_id = str(request.form.get("uuid"))
        desc = request.form.get("text")

        folder_path = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        os.makedirs(folder_path, exist_ok=True)

        input_file = []

        # SAVE FILES
        for file in request.files.values():
            if file and file.filename != "":
                filename = secure_filename(file.filename)
                file_path = os.path.join(folder_path, filename)

                file.save(file_path)
                input_file.append(filename)

        # SAVE DESCRIPTION (once)
        desc_path = os.path.join(folder_path, "desc.txt")
        with open(desc_path, "w") as f:
            f.write(desc if desc else "")

        # CREATE input.txt (once)
        input_txt_path = os.path.join(folder_path, "input.txt")
        with open(input_txt_path, "w") as f:
            for fl in input_file:
                f.write(f"file '{fl}'\n")
                f.write("duration 1\n")

    return render_template("create.html", myuid=myuid)


@app.route("/gallery")
def gallery():
    reels = os.listdir("static/reels")
    return render_template("gallery.html", reels=reels)

app.run(debug=True)