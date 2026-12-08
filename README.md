# Meme Generator

School project for Docker. It is a small web app made with Python (Flask) and Pillow where you can upload a picture, write the top and bottom text and get a meme back.

## Running with Docker

Build the image:

    docker build -t meme-generator .

Run it:

    docker run -p 5000:5000 meme-generator

Then go to http://localhost:5000 in the browser.

You can also use docker compose:

    docker compose up --build

The GitHub Actions workflow in .github/workflows builds the image on every push to check that it still works.
