import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

u = User.objects.get(username='admin')
u.set_password('admin123')
u.save()
print('✓ Admin password set to: admin123')
print('  Username: admin')
print('  Access admin panel at: http://localhost:8000/admin')
