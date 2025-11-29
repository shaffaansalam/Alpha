from django.db import models
from django.contrib.auth.models import User

class Tutor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=150, default="")
    email = models.EmailField(blank=True, null=True, default="")
    contact = models.CharField(max_length=20, default="")
    expertise = models.CharField(max_length=200, default="")
    image = models.ImageField(upload_to='tutors/', null=True, blank=True)
    batches = models.ManyToManyField("Batch", related_name="tutor_batches", blank=True)
    tutor_id = models.AutoField(primary_key=True)

    def __str__(self):
       return self.name



class Batch(models.Model):
    batch_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True, default="")
    start_date = models.DateField()
    end_date = models.DateField()
    tutor = models.ForeignKey(Tutor,on_delete=models.SET_NULL,null=True,blank=True)
    image = models.ImageField(upload_to='batches/', blank=True, null=True)

    def __str__(self):
        return self.name


class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('tutor', 'Tutor'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    name = models.CharField(max_length=150, default="")
    contact = models.CharField(max_length=20, default="")
    batch = models.ForeignKey('Batch', on_delete=models.SET_NULL, null=True, blank=True)
    image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200, default="")
    email = models.EmailField(unique=True,null=True, blank=True)
    contact = models.CharField(max_length=20, default="")
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True)
    image = models.ImageField(upload_to='students/', null=True, blank=True)


    def __str__(self):
        return self.name


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Holiday', 'Holiday'),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('student', 'date')
