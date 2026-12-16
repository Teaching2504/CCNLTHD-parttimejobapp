from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    pass

class BaseModel(models.Model):
    active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    updated_date = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        abstract = True
        ordering = ['-id']

class JobCategory(BaseModel):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Job(BaseModel):
    title = models.CharField(max_length=100)
    description = models.TextField()
    skills = models.TextField()
    salary = models.CharField(max_length=120)
    working_times = models.CharField(max_length=120)
    location = models.CharField(max_length=255)

    category = models.ForeignKey(JobCategory, on_delete=models.PROTECT, related_name='jobs')

    def __str__(self):
        return self.title

class Employer(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employer')
    company = models.CharField(max_length=255)
    tax_code = models.CharField(max_length=50, unique=True)
    description = models.TextField(null=True, blank=True)
    address = models.TextField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.company
