import os
import uuid
from flask import Flask, request, render_template
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

PORT = int(os.environ.get("PORT", 5000))
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def split_text(draw, text, font, max_width):
    words = text.split(" ")
    lines = []
    line = ""
    for word in words:
        if line == "":
            test = word
        else:
            test = line + " " + word
        if draw.textlength(test, font=font) <= max_width:
            line = test
        else:
            if line != "":
                lines.append(line)
            line = word
    if line != "":
        lines.append(line)
    return lines


def write_text(draw, text, font, width, y):
    lines = split_text(draw, text, font, width - 20)
    for line in lines:
        x = (width - draw.textlength(line, font=font)) / 2
        draw.text((x, y), line, font=font, fill="white", stroke_width=3, stroke_fill="black")
        y = y + font.size + 5


def make_meme(file, top, bottom):
    image = Image.open(file).convert("RGB")
    if image.width > 1000:
        image = image.resize((1000, int(image.height * 1000 / image.width)))

    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(FONT, int(image.width / 10))

    if top != "":
        write_text(draw, top.upper(), font, image.width, 10)
    if bottom != "":
        lines = split_text(draw, bottom.upper(), font, image.width - 20)
        y = image.height - 10 - len(lines) * (font.size + 5)
        write_text(draw, bottom.upper(), font, image.width, y)

    name = str(uuid.uuid4()) + ".png"
    image.save("static/memes/" + name)
    return name


@app.route("/")
def index():
    return render_template("index.html", error="")


@app.route("/generate", methods=["POST"])
def generate():
    file = request.files.get("image")
    top = request.form.get("top_text", "").strip()
    bottom = request.form.get("bottom_text", "").strip()

    if file == None or file.filename == "":
        return render_template("index.html", error="Please choose an image")
    if top == "" and bottom == "":
        return render_template("index.html", error="Write at least one text")

    try:
        name = make_meme(file, top, bottom)
    except Exception as e:
        return render_template("index.html", error="Could not make the meme: " + str(e))

    in_docker = os.path.exists("/.dockerenv")
    return render_template("result.html", meme="memes/" + name, in_docker=in_docker, container=os.environ.get("HOSTNAME", ""))


if __name__ == "__main__":
    if not os.path.exists("static/memes"):
        os.makedirs("static/memes")
    app.run(host="0.0.0.0", port=PORT)
