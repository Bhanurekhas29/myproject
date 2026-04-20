# ShopEase – Django E-Commerce (Add Product)

Project: myproject | App: myapp

## Setup

```bash
pip install django pillow
cd myproject
python manage.py migrate
python manage.py runserver
```

## URLs
| URL | Page |
|-----|------|
| http://127.0.0.1:8000/ | Product listing (storefront) |
| http://127.0.0.1:8000/admin/ | Admin panel |

Admin login: **admin / admin123**

## How to Add a Product
1. Go to http://127.0.0.1:8000/admin/
2. Login with admin / admin123
3. Click **Categories → Add** → create a category first
4. Click **Products → Add** → fill in the form and save
5. Visit http://127.0.0.1:8000/ to see your product live
