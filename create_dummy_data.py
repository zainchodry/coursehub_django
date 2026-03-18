import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'coursehub.settings')
django.setup()

from accounts.models import User
from courses.models import Category, Course

# Create Users
admin, _ = User.objects.get_or_create(username='admin', defaults={'email': 'admin@test.com', 'role': 'admin', 'is_staff': True, 'is_superuser': True})
if _: admin.set_password('admin123'); admin.save()

instructor, _ = User.objects.get_or_create(username='instructor1', defaults={'email': 'instructor@test.com', 'role': 'instructor', 'first_name': 'John', 'last_name': 'Doe'})
if _: instructor.set_password('instructor123'); instructor.save()

student, _ = User.objects.get_or_create(username='student1', defaults={'email': 'student@test.com', 'role': 'student', 'first_name': 'Jane', 'last_name': 'Smith'})
if _: student.set_password('student123'); student.save()

# Create Categories
dev_cat, _ = Category.objects.get_or_create(name='Development')
design_cat, _ = Category.objects.get_or_create(name='Design')

# Create Courses
Course.objects.get_or_create(
    title='Complete Python Bootcamp',
    defaults={'description': 'Learn Python from scratch. Master the fundamentals and advanced topics.', 'price': 89.99, 'duration': '20 hours', 'difficulty': 'beginner', 'category': dev_cat, 'instructor': instructor, 'whatsapp_group_link': 'https://chat.whatsapp.com/dummy'}
)
Course.objects.get_or_create(
    title='Advanced UI/UX Design',
    defaults={'description': 'Master Figma and learn to create stunning user interfaces and experiences.', 'price': 129.99, 'duration': '15 hours', 'difficulty': 'advanced', 'category': design_cat, 'instructor': instructor, 'whatsapp_group_link': 'https://chat.whatsapp.com/dummy'}
)
print("Dummy data created successfully!")
