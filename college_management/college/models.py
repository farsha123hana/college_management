from django.db import models
from django.contrib.auth.models import User

# from django.contrib.auth.models import AbstractUser
# Create your models here.
# class CustomUser(AbstractUser):
#     # Add custom fields if needed
#     role = models.CharField(max_length=10, choices=[('admin', 'Admin'), ('student', 'Student'), ('teacher', 'Teacher')], default='student')


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    place = models.CharField(max_length=100)
    address = models.TextField()
    phone_no = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    

    def __str__(self):
        return self.user.username
class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_no = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username
