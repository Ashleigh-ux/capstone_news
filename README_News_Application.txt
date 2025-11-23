News Application (Capstone Project)
-------------------------------------------------------
This project is my Django News Application created as part of my HyperionDev Software Engineering course.
It is a simple but well-structured app that allows users to view news articles, check individual details, 
and review pending articles through a clean web interface.

1. Project Overview
-------------------------------------------------------
The app is built with Django and Django REST Framework. 
It allows articles to be created, reviewed, and displayed once approved. 
I designed the website with a consistent red theme using Bootstrap and custom CSS styling to make it look professional and easy to navigate.

2. Main Features
-------------------------------------------------------
1. Displays all approved articles on the home page.
2. Shows detailed pages for each article.
3. Includes a review section for pending articles.
4. Provides an admin panel to manage users, articles, publishers, and newsletters.
5. Contains REST API endpoints for Articles, Publishers, and Newsletters.
6. Styled with Bootstrap 5 and a custom red theme.

3. Project Structure
-------------------------------------------------------
news-capstone/
│
├── core/              # Django settings and main URLs
├── news/              # Main app with models, views, and templates
│   ├── templates/news/
│   │   ├── home.html
│   │   ├── article_detail.html
│   │   └── review_articles.html
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── static/css/        # Custom styling
│   └── style.css
├── templates/         # Shared base template
│   └── base.html
├── db.sqlite3         # SQLite database
└── manage.py

4. Technologies Used
-------------------------------------------------------
1. Python 3
2. Django 5
3. Django REST Framework
4. Bootstrap 5
5. HTML and CSS

5. How to Run the Project
-------------------------------------------------------
1. Run migrations:
   python manage.py migrate

2. Create a superuser (if needed):
   python manage.py createsuperuser

3. Run the server:
   python manage.py runserver

4. Open the application in a web browser at:
   http://127.0.0.1:8000/

6. Reflection
-------------------------------------------------------
This project helped me understand Django more deeply, especially how models, views, and templates connect to form 
a complete web application. I also learned how REST APIs work with Django REST Framework and how to apply consistent 
front-end styling using HTML, Bootstrap, and CSS. Creating the red theme helped me give the app a professional news 
website feel while keeping it simple and user-friendly.

7. Author
-------------------------------------------------------
Ashleigh Nicholas
Student Software Developer — HyperionDev
