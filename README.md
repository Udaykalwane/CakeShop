# CakeShop

A Django-based cake shop web application built with Python and Django.

## Live Demo

[Open CakeShop website](https://cakeshop-udaykalwane.onrender.com)

## Source Code

[View this project on GitHub](https://github.com/Udaykalwane/CakeShop)

## Screenshots

### Homepage
![CakeShop Homepage](<Homepage.png>)

### Shopping Cart
![CakeShop Shopping Cart](<Shopping Cart.png>)

### Signup Page
![CakeShop Signup Page](<Signup Page.png>)

## Project overview

CakeShop is a web application project for a cake shop. It includes Django apps for the main project and store functionality, HTML templates, CSS styling, and cake images.

## Built with

- Python
- Django
- HTML
- CSS
- SQLite for local development
- Pillow for image handling

## Project structure

```text
CakeShop/
├── cakeShop/          # Django project configuration
├── cakeShop_pro/      # Main application
├── store/             # Store application
├── templates/         # HTML templates
├── static/            # CSS and other static files
├── media/             # Uploaded and project images
├── manage.py
└── requirements.txt
```

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Udaykalwane/CakeShop.git
   cd CakeShop
   ```

2. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open the local website at http://127.0.0.1:8000/. This address works only on the computer where you started the development server.

   **For recruiters and other visitors:** use the [public CakeShop demo](https://cakeshop-udaykalwane.onrender.com).

## Notes

- This repository is the source code for the project.
- The local SQLite database and environment files are excluded from Git.
- Configure secret keys and other environment-specific settings securely before deploying.

## Status

Development project. Production deployment and configuration should be reviewed before public use.
