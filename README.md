# Ashish's Blog

A simple Django blog application to display and view blog posts dynamically.

## 🎯 Features

- **Display Posts** - View all blog posts on homepage
- **Dynamic URLs** - Each post has its own page (e.g., `/post/1`)
- **Post Details** - Read full post content
- **Simple Design** - Clean and responsive UI
- **SQLite Database** - Easy setup, no extra configuration

## 📋 Requirements

- Python 3.8+
- Django 6.0+

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/blog.git
cd blog/myproject
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Django
```bash
pip install django
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create superuser (for admin panel)
```bash
python manage.py createsuperuser
```

### 6. Run development server
```bash
python manage.py runserver
```

Visit: `http://localhost:8000/`

## 📁 Project Structure

```
myproject/
├── myapp/                 # Main app
│   ├── models.py          # Post model
│   ├── views.py           # index & post views
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin config
│   └── migrations/        # Database changes
├── templates/             # HTML templates
│   ├── index.html         # Homepage (all posts)
│   └── post.html          # Single post page
├── myproject/             # Project settings
│   ├── settings.py        # Django configuration
│   ├── urls.py            # Main URLs
│   └── wsgi.py
├── static/                # CSS, JS, images (if any)
├── db.sqlite3             # SQLite database
├── manage.py              # Django CLI
└── README.md              # This file
```

## 🔑 Usage

### View All Posts
1. Go to `http://localhost:8000/`
2. See list of all blog posts with preview
3. Click on any post to read full content

### Read Full Post
1. Click on a post from homepage
2. URL changes to `/post/1`, `/post/2`, etc.
3. Read full post content
4. Click "back" to return to homepage

### Add Posts (Admin)
1. Go to `http://localhost:8000/admin/`
2. Login with superuser credentials
3. Click "Posts" and add new post
4. Fill in: Title, DateTime, Description
5. Save and it appears on homepage

## 📚 Database Model

### Post Model
```python
class Post(models.Model):
    title = models.CharField(max_length=100)
    datetime = models.DateTimeField(default=datetime.now, blank=True)
    description = models.CharField(max_length=100000)
```

## 🌐 URLs

| URL | Purpose |
|-----|---------|
| `/` | Homepage - List all posts |
| `/post/1` | View post with id=1 |
| `/post/2` | View post with id=2 |
| `/admin/` | Django admin panel |

## 📝 Common Commands

```bash
# Create migrations (after changing models.py)
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Run on different port
python manage.py runserver 8001

# Access Django shell
python manage.py shell

# Create new app
python manage.py startapp appname
```

## 🚨 Troubleshooting

### Port 8000 already in use
```bash
# Use different port
python manage.py runserver 8001

# Or kill the process
sudo kill -9 <PID>
```

### "No such table" error
```bash
# Run migrations
python manage.py migrate
```

### Admin panel not accessible
```bash
# Create superuser again
python manage.py createsuperuser

# Check you're using correct URL
# http://localhost:8000/admin/
```

## 🔒 Security Notes

- **Never** commit `db.sqlite3` to production
- **Never** share your `SECRET_KEY`
- Set `DEBUG = False` before deploying
- Use environment variables for sensitive data

## 🎨 Technologies Used

- **Django** - Web framework
- **Python** - Programming language
- **SQLite** - Database
- **HTML/CSS** - Frontend

## 📄 License

This project is open source and available under the MIT License.

## 🎓 Learning Resources

- [Django Official Documentation](https://docs.djangoproject.com/)
- [freeCodeCamp Django Course](https://www.youtube.com/c/freeCodeCamp)
- [Real Python Django Tutorials](https://realpython.com/tutorials/django/)

---

**Happy blogging!** 🚀