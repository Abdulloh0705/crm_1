from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone_number = models.CharField(max_length=15)
class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="teacher")
    full_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=25,default="uzbek")
    salary = models.DecimalField(max_digits=12, decimal_places=3)
    group_info = models.CharField(max_length=10)
    id_series = models.CharField(max_length=9)
    jshshir = models.CharField(max_length=14)
    birth_date= models.DateField()
    accepted_at = models.DateField()
    avatar = models.ImageField(upload_to="images/avatars/", blank=True, null=True)
    def __str__(self):
        return self.full_name
class TeacherGroup(models.Model):
    title = models.CharField(max_length=10)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True,related_name="group")
    created_at = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)
    def __str__(self):
        if self.teacher:
            return f"{self.title} - Teacher: {self.teacher.full_name}"
        return f"{self.title} - No Teacher"
    class Meta:
        verbose_name = "Teacher Group"
        verbose_name_plural = "Teacher Groups"