from django.db import models

# Create your models here.

from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser


# 1️⃣ Custom User with Roles
class User(AbstractUser):
    ADMIN = 'ADMIN'
    FACULTY = 'FACULTY'
    HOD = 'HOD'
    STUDENT = 'STUDENT'

    ROLE_CHOICES = (
        (ADMIN, 'Admin'),
        (FACULTY, 'Faculty'),
        (HOD, 'HOD'),
        (STUDENT, 'Student'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

# 2️⃣ Subject Model
class Subject(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.name

# 3️⃣ Student Model
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='student')
    roll_number = models.CharField(max_length=50)
    semester = models.IntegerField()

    def __str__(self):
        return self.roll_number


# 4️⃣ Result Model (Main Model)
class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    marks_obtained = models.FloatField()
    max_marks = models.FloatField(default=100)

    def percentage(self):
        return (self.marks_obtained / self.max_marks) * 100

    def __str__(self):
        return f"{self.student.roll_number} - {self.subject.code}"


# 5️⃣ Uploaded File Model (For CSV tracking)
class UploadedResultFile(models.Model):
    file = models.FileField(upload_to='result_uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Uploaded on {self.uploaded_at}"
