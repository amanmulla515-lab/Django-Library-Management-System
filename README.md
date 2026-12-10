# 📚 Library Management System

A web-based Library Management System developed using **Python, Django, PostgreSQL, HTML, and CSS**. This project helps manage library operations such as book records, categories, members, book issuing, and book returns through a user-friendly dashboard.

## 🚀 Features

- **Dashboard:** View library statistics and recent book records.
- **Category Management:** Add, view, edit, delete, and search book categories.
- **Book Management:** Manage book details, ISBN, author, publisher, and availability.
- **Member Management:** Maintain library member information.
- **Issue Books:** Record books issued to members.
- **Return Books:** Manage returned books and availability.
- **Reports:** View library-related information and statistics.
- **Admin Panel:** Manage application data through Django Admin.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| PostgreSQL | Database |
| HTML5 | Web page structure |
| CSS3 | Styling and layout |
| Bootstrap (if used) | Responsive design |

## 📂 Project Structure

```text
Library Management System/
│
├── LibraryProject/
│   ├── LibraryProject/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── myapp/
│   │   ├── migrations/
│   │   ├── templates/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   └── admin.py
│   │
│   ├── templates/
│   │   └── myapp/
│   │
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   │
│   ├── manage.py
│   └── .env
│
├── myenv/
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/library-management-system.git
```

### 2. Navigate to the Project Directory

```bash
cd library-management-system
cd LibraryProject
```

### 3. Create a Virtual Environment

```bash
py -m venv myenv
```

Activate it on Windows:

```bash
myenv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure PostgreSQL Database

Create a PostgreSQL database:

```sql
CREATE DATABASE library_db;
```

Create a `.env` file in the directory where `manage.py` is located:

```env
DB_NAME=library_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

Replace `your_password` with your PostgreSQL password.

### 6. Apply Migrations

```bash
py manage.py makemigrations
py manage.py migrate
```

### 7. Create Superuser

```bash
py manage.py createsuperuser
```

### 8. Run the Development Server

```bash
py manage.py runserver
```

Open your browser:

**Application:** http://127.0.0.1:8000/

**Admin Panel:** http://127.0.0.1:8000/admin/

## 📊 Database Models

The project includes the following main models:

- **Category:** Stores book categories.
- **Book:** Stores book information, ISBN, author, and available copies.
- **Member:** Stores library member details.
- **Loan:** Stores book issue and return records.

## 🔐 Environment Variables

Sensitive database credentials are stored in a `.env` file.

**Important:** Never upload your `.env` file or database password to GitHub. Add `.env` and your virtual environment folder to `.gitignore`.

## 🎯 Project Objective

The main objective of this project is to simplify library operations by providing a centralized web application for managing books, categories, members, and lending activities.

## 👨‍💻 Author

**Aman Raju Mulla**

Artificial Intelligence and Machine Learning Graduate

## 📌 Future Enhancements

- Advanced search and filtering.
- Automatic fine calculation.
- Book availability notifications.
- Export reports to PDF and Excel.
- Improved responsive dashboard.

---

⭐ If you find this project useful, feel free to explore the repository!