# Django News Project

A full-featured Django-based news platform with user authentication, article management, comments, likes, bookmarks, and notifications.

## Features

- **User Authentication**: User registration, login, password reset, and profile management
- **Article Management**: Create, read, update, and delete articles with approval workflow
- **Comments System**: Add, edit, and delete comments on articles
- **Likes & Bookmarks**: Like articles and save articles to bookmarks
- **Notifications**: Real-time notifications for user interactions
- **Admin Panel**: Django admin interface for content management
- **Responsive Design**: CSS-based responsive layout

## Project Structure

```
news_project_django/
├── accounts/              # User authentication and profiles
│   ├── models.py         # User-related models
│   ├── views.py          # Authentication views
│   ├── forms.py          # User forms
│   ├── urls.py           # Auth URL routing
│   └── templates/        # Auth templates
├── articles/             # Article management
│   ├── models.py         # Article models
│   ├── views.py          # Article views
│   ├── forms.py          # Article forms
│   ├── decorators.py     # Custom decorators
│   ├── urls.py           # Article URL routing
│   └── templates/        # Article templates
├── comments/             # Comments functionality
│   ├── models.py         # Comment models
│   ├── views.py          # Comment views
│   ├── forms.py          # Comment forms
│   ├── urls.py           # Comment URL routing
│   └── templates/        # Comment templates
├── likes/                # Likes functionality
│   ├── models.py         # Like models
│   ├── views.py          # Like views
│   ├── forms.py          # Like forms
│   ├── urls.py           # Like URL routing
│   └── templates/        # Like templates
├── bookmarks/            # Bookmarks functionality
│   ├── models.py         # Bookmark models
│   ├── views.py          # Bookmark views
│   ├── urls.py           # Bookmark URL routing
│   └── templates/        # Bookmark templates
├── notifications/        # Notifications system
│   ├── models.py         # Notification models
│   ├── views.py          # Notification views
│   ├── urls.py           # Notification URL routing
│   └── templates/        # Notification templates
├── news/                 # Main project settings
│   ├── settings.py       # Django settings
│   ├── urls.py           # Root URL configuration
│   ├── asgi.py          # ASGI config
│   └── wsgi.py          # WSGI config
├── templates/            # Base templates
├── static/               # Static files (CSS, JS, images)
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
└── db.sqlite3           # SQLite database
```

## Technology Stack

- **Backend**: Django 5.2.12
- **Database**: SQLite (development), PostgreSQL (production recommended)
- **Frontend**: HTML, CSS, JavaScript
- **Python**: 3.8+

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## Installation

### 1. Clone or Extract the Project

```bash
cd news_project_django
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to enter your admin username, email, and password.

### 6. Collect Static Files (Production)

```bash
python manage.py collectstatic
```

## Running the Project

### Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

### Access Admin Panel

Navigate to `http://127.0.0.1:8000/admin/` and log in with your superuser credentials.

## Configuration

### Django Settings

Edit `news/settings.py` to configure:

- Database settings
- Email configuration
- Static files location
- Allowed hosts
- Secret key (change in production)

### Environment Variables

Create a `.env` file in the project root for sensitive configurations:

```
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

## API Endpoints

### Accounts

- `GET /accounts/register/` - User registration
- `GET /accounts/login/` - User login
- `GET /accounts/logout/` - User logout
- `GET /accounts/profile/` - User profile
- `GET /accounts/password-reset/` - Password reset

### Articles

- `GET /articles/` - List all articles
- `GET /articles/<id>/` - Article detail
- `POST /articles/create/` - Create new article (authenticated)
- `POST /articles/<id>/update/` - Update article (owner only)
- `POST /articles/<id>/delete/` - Delete article (owner only)
- `GET /articles/pending/` - Pending articles (staff only)
- `GET /articles/my-articles/` - User's articles

### Comments

- `POST /comments/<article_id>/add/` - Add comment
- `POST /comments/<id>/edit/` - Edit comment
- `POST /comments/<id>/delete/` - Delete comment

### Likes

- `POST /likes/article/<id>/` - Like/unlike article
- `GET /likes/article/<id>/` - Get article likes count

### Bookmarks

- `POST /bookmarks/article/<id>/` - Save/unsave article
- `GET /bookmarks/saved/` - View saved articles

### Notifications

- `GET /notifications/` - View notifications
- `POST /notifications/<id>/mark-as-read/` - Mark notification as read

## Database Models

### User (Account)

- Custom user model with profile information
- Email verification support
- Profile picture

### Article

- Title, content, author
- Publication status (draft, published, pending)
- Creation and update timestamps
- Approval workflow for new articles

### Comment

- Comment text, author
- Associated article
- Creation and update timestamps

### Like

- User who liked
- Associated article
- Timestamp

### Bookmark

- User who bookmarked
- Associated article
- Creation timestamp

### Notification

- Recipient user
- Content describing the notification
- Read/unread status
- Timestamp

## Testing

Run the test suite:

```bash
python manage.py test
```

Test a specific app:

```bash
python manage.py test accounts
python manage.py test articles
```

## Development Guidelines

### Creating a New App

```bash
python manage.py startapp appname
```

### Making Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Admin User

```bash
python manage.py createsuperuser
```

## Common Issues & Solutions

### Port Already in Use

Change the port when running the server:

```bash
python manage.py runserver 8001
```

### Migration Errors

Reset migrations (development only):

```bash
python manage.py migrate --fake-initial
```

### Static Files Not Loading

Ensure `DEBUG=False` is set in production and run:

```bash
python manage.py collectstatic
```

## Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn news.wsgi:application
```

### Using uWSGI

```bash
pip install uwsgi
uwsgi --http :8000 --wsgi-file news/wsgi.py --master --processes 4 --threads 2
```

### Production Checklist

- [ ] Change `DEBUG = False` in settings.py
- [ ] Update `ALLOWED_HOSTS`
- [ ] Set `SECRET_KEY` to a secure random value
- [ ] Configure email settings
- [ ] Set up a production database (PostgreSQL recommended)
- [ ] Use environment variables for sensitive data
- [ ] Configure CORS if needed
- [ ] Set up HTTPS/SSL
- [ ] Configure static and media file serving
- [ ] Set up proper logging

## Security Considerations

- Always use strong, unique `SECRET_KEY` in production
- Set `DEBUG = False` in production
- Use environment variables for sensitive data
- Implement rate limiting for APIs
- Use HTTPS in production
- Validate and sanitize all user inputs
- Use Django's CSRF protection
- Implement proper authentication and authorization

## Performance Optimization

- Use database indexes on frequently queried fields
- Implement caching (Django cache framework)
- Use select_related() and prefetch_related() in queries
- Minify CSS and JavaScript
- Use a CDN for static files
- Set up proper logging and monitoring

## Future Enhancements

- [ ] Email notifications
- [ ] Real-time notifications using WebSockets
- [ ] Social sharing features
- [ ] Advanced search functionality
- [ ] User reputation system
- [ ] Article recommendation engine
- [ ] Mobile application
- [ ] API documentation with Swagger
- [ ] Celery for async tasks
- [ ] Redis caching

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Create a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue on the project repository.

## Changelog

### Version 1.0.0

- Initial release
- Basic article management
- User authentication
- Comments system
- Likes and bookmarks
- Notifications

---

**Last Updated**: March 2026
