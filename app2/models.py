from django.db import models
from datetime import datetime


# -------------------------
# STUDENT MODEL
# -------------------------
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    student_class = models.CharField(max_length=10)
    authorized = models.BooleanField(default=False)

    def __str__(self):
        return self.name


# -------------------------
# ATTENDANCE MODEL
# -------------------------
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField(default=datetime.now)
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    stayed_time = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.student.name} - {self.date}"