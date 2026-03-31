"""
Production Deployment Checklist for Disaster Prediction System

Complete these steps before deploying to production.
"""

# SECURITY & ENVIRONMENT

☐ Generate secure SECRET_KEY in settings.py
   from django.core.management.utils import get_random_secret_key
   print(get_random_secret_key())

☐ Set DEBUG = False in settings.py

☐ Set ALLOWED_HOSTS with your domains:
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

☐ Update CSRF_TRUSTED_ORIGINS

☐ Configure CORS_ALLOWED_ORIGINS for frontend

☐ Set secure cookie flags:
   SESSION_COOKIE_SECURE = True
   CSRF_COOKIE_SECURE = True
   CSRF_COOKIE_HTTPONLY = True
   SESSION_COOKIE_HTTPONLY = True


# DATABASE

☐ Switch from SQLite to PostgreSQL or MySQL:
   pip install psycopg2-binary  # for PostgreSQL

☐ Update DATABASES in settings.py:
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'disaster_db',
           'USER': 'db_user',
           'PASSWORD': 'secure_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }

☐ Create database and user:
   createdb disaster_db
   createuser -P db_user

☐ Run migrations:
   python manage.py migrate


# STATIC & MEDIA FILES

☐ Create absolute paths for static/media:
   STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
   MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

☐ Collect static files:
   python manage.py collectstatic --noinput

☐ Configure web server to serve static/media files


# CACHING & SESSIONS

☐ Configure Redis/Memcached for caching:
   CACHES = {
       'default': {
           'BACKEND': 'django_redis.cache.RedisCache',
           'LOCATION': 'redis://127.0.0.1:6379/1',
       }
   }

☐ Use Redis for sessions:
   SESSION_ENGINE = 'django.contrib.sessions.backends.cache'
   SESSION_CACHE_ALIAS = 'default'


# LOGGING & MONITORING

☐ Configure logging:
   LOGGING = {
       'version': 1,
       'formatters': {
           'verbose': {
               'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}'
           },
       },
       'handlers': {
           'file': {
               'level': 'INFO',
               'class': 'logging.handlers.RotatingFileHandler',
               'filename': '/var/log/django/disaster.log',
               'maxBytes': 1024*1024*15,
               'backupCount': 10,
           },
       },
       'root': {
           'handlers': ['file'],
           'level': 'INFO',
       },
   }

☐ Setup email backend for error notifications:
   EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
   EMAIL_HOST = 'smtp.gmail.com'
   EMAIL_PORT = 587
   EMAIL_USE_TLS = True
   EMAIL_HOST_USER = 'your-email@gmail.com'
   EMAIL_HOST_PASSWORD = 'app-password'


# DEPLOYMENT OPTIONS

Option 1: Gunicorn + Nginx
---
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4

Option 2: Docker
---
docker build -t disaster-pred:1.0 .
docker run -d -p 80:8000 disaster-pred:1.0

Option 3: Heroku
---
pip install heroku
heroku create your-app-name
git push heroku main

Option 4: AWS EC2
---
pip install -r requirements.txt
supervisorctl start all


# SSL/HTTPS

☐ Install SSL certificate
   - Use Let's Encrypt (free)
   - Set up automatic renewal

☐ Enable HTTPS redirects:
   SECURE_SSL_REDIRECT = True

☐ Set HSTS headers:
   SECURE_HSTS_SECONDS = 31536000
   SECURE_HSTS_INCLUDE_SUBDOMAINS = True
   SECURE_HSTS_PRELOAD = True


# BACKUP & RECOVERY

☐ Setup automated backups:
   - Database backups daily
   - Media files backup
   - Configuration backup

☐ Create backup script:
   pg_dump disaster_db > backup_$(date +%Y%m%d).sql

☐ Store backups offsite (AWS S3, Google Cloud, etc.)


# TESTING & QA

☐ Run all tests:
   python manage.py test

☐ Load test with production settings:
   python manage.py runserver --settings=config.settings.production

☐ Performance test using:
   - Django Debug Toolbar
   - django-silk
   - New Relic

☐ Security scan:
   python manage.py check --deploy


# MONITORING

☐ Setup uptime monitoring (Pingdom, UptimeRobot)

☐ Configure error tracking (Sentry):
   pip install sentry-sdk
   import sentry_sdk
   sentry_sdk.init("your-sentry-dsn")

☐ Monitor disk space, CPU, memory

☐ Setup alerts for critical errors


# POST-DEPLOYMENT

☐ Test all features in production environment

☐ Verify email notifications work

☐ Test database backups

☐ Monitor logs for errors

☐ Test disaster recovery process

☐ Document deployment procedure

☐ Create runbook for common issues


# PERFORMANCE OPTIMIZATION

☐ Enable gzip compression

☐ Optimize database queries (use select_related, prefetch_related)

☐ Implement caching strategy

☐ Minify CSS and JavaScript

☐ Optimize images

☐ Use CDN for static files

☐ Enable query analysis and optimization


# SECURITY HARDENING

☐ Use environment variables for secrets

☐ Implement rate limiting:
   pip install django-ratelimit

☐ Add security headers

☐ Regular security updates

☐ SQL injection prevention (Django ORM does this)

☐ CSRF protection enabled

☐ XSS protection enabled

☐ Permission system configured


# DOCUMENTATION

☐ Document deployment process

☐ Document architecture

☐ Document backup procedure

☐ Document scaling strategy

☐ Document troubleshooting guide

☐ Create admin documentation

☐ Create API documentation


# FINAL CHECKLIST

☐ All tests passing
☐ No DEBUG statements left
☐ SECRET_KEY secured
☐ Database secured
☐ SSL certificate installed
☐ Backups configured
☐ Monitoring enabled
☐ Error tracking enabled
☐ Logging configured
☐ Performance optimized
☐ Documentation complete
☐ Team trained on operation

---

Deployment Approved: ☐ Yes  ☐ No

Date: ___________
By: ___________
