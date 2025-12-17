# Simple Inventory Product Management System

A beginner-friendly, fully functional **web-based inventory management system** built with **Django**.  
This project was created as a **first Django project** and demonstrates core Django concepts such as models, views, templates, forms, URLs, and the admin panel.

It supports complete **CRUD operations (Create, Read, Update, Delete)** for managing products and categories.

---

## 🚀 Features

- View all products in a clean table (name, category, quantity, price)
- Add new products
- View detailed product information
- Edit existing products
- Delete products with confirmation
- Organize products into categories
- Simple, responsive layout with basic CSS
- Django Admin Panel for quick data management

---

## 📁 Project Structure

```
SimpleInventoryProductManagementSystem/
├── manage.py
├── db.sqlite3
├── SimpleInventoryProductManagementSystem/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── inventory/
    ├── migrations/
    │   ├── 0001_initial.py
    │   └── (other migration files)
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    └── templates/
        └── inventory/
            ├── base.html
            ├── product_list.html
            ├── product_detail.html
            ├── product_form.html
            └── product_confirm_delete.html
```

---

## ✅ Prerequisites

- Python **3.8 or higher**
- Django

---

## ▶️ How to Run the Project

1. Open the project folder in PyCharm or any editor.

2. Apply database migrations:

```bash
python manage.py migrate
```

3. (Optional but recommended) Create an admin user:

```bash
python manage.py createsuperuser
```

4. Start the development server:

```bash
python manage.py runserver
```

5. Open your browser:

- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## 🧑‍💻 Usage

### Web Interface
- Home page shows all products.
- Click **Add New Product** to add items.
- Click product name to view details.
- Use **Edit** or **Delete** to manage products.

### Admin Panel
- Manage products and categories easily.
- Useful for adding test data quickly.

---

## 🗃️ Models

### Category
- `name` (CharField)

### Product
- `name` (CharField)
- `description` (TextField, optional)
- `quantity` (PositiveIntegerField)
- `price` (DecimalField)
- `category` (ForeignKey to Category, optional)

---

## 🛠️ Technologies Used

- **Django** – Python web framework
- **SQLite** – Default lightweight database
- **HTML & CSS** – Simple frontend styling

---

## 🔮 Possible Future Enhancements

- User authentication
- UI improvements 

---

## 📌 Conclusion

This project is perfect for learning **Django fundamentals** and serves as a strong foundation for more advanced applications.

Happy Coding! 🚀  

**Created as a first Django project – December 2025**
