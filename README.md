News Application – Capstone Project

This project is my Django News Application for the Capstone task.
It helped me practise Django, documentation using Sphinx, working with Git branches, and containerising an app with Docker.

1. Running the Project Using a Virtual Environment
Create and activate the virtual environment:
python -m venv .venv
.\.venv\Scripts\activate

Install dependencies:
pip install -r requirements.txt

Apply migrations:
python manage.py migrate

Run the server:
python manage.py runserver


Now open your browser and go to:

http://127.0.0.1:8000

2. Running the Project Using Docker
Build the Docker image:
docker build -t news-capstone .

Run the Docker container:
docker run -p 8000:8000 news-capstone


Open your browser at:

http://127.0.0.1:8000

3. Sphinx Documentation

Documentation has been created using Sphinx and is located at:

docs/_build/html/index.html


This includes auto-generated documentation for the project modules after adding docstrings.

4. Notes

The project uses SQLite as the development database.

No passwords, API keys, or secret values are included anywhere.

Branches used in this project:

master

docs

container