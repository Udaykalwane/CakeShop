# CakeShop

A Django-based cake shop web application showcasing an online storefront, product browsing, user accounts, a shopping cart, and a cash-on-delivery checkout flow.

<p align="center">
  <a href="https://cakeshop-udaykalwane.onrender.com/"><strong>Live Demo</strong></a>
  ·
  <a href="https://github.com/Udaykalwane/CakeShop"><strong>Source Code</strong></a>
</p>

## Screenshots

| Store homepage | Shopping cart |
|---|---|
| ![CakeShop homepage](Homepage.png) | ![Shopping cart](Shopping%20Cart.png) |

![Signup page](Signup%20Page.png)

## Features

- Browse the cake storefront and product catalogue.
- User registration and account access.
- Shopping cart experience.
- Checkout flow with cash on delivery.
- Django-powered server-side application.
- Public demo hosted on Render.

## Technology Stack

| Layer | Tools |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Image handling | Pillow |
| Deployment | Render |

## Run Locally

**Requirements:** Python and Git.

```powershell
git clone https://github.com/Udaykalwane/CakeShop.git
cd CakeShop
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open **http://127.0.0.1:8000/** for local development. The [public CakeShop demo](https://cakeshop-udaykalwane.onrender.com/) is available as a hosted showcase.

## Demo Notes

- Cash on delivery is the checkout method shown by this project.
- Online payment processing is not configured.
- The hosted version is a portfolio demonstration. Do not enter real payment information.
- Free hosting and its local database storage may not provide durable production data storage.

## Skills Demonstrated

Django application development, product catalogue presentation, user authentication, shopping cart workflows, checkout logic, relational data handling, and deployment.

## Author

**Uday Kalwane** · [GitHub](https://github.com/Udaykalwane)
