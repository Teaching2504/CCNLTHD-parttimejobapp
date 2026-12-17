from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Quản trị viên'
        EMPLOYER = 'EMPLOYER', 'Nhà tuyển dụng'
        APPLICANT = 'APPLICANT', 'Ứng viên'
    avatar = models.ImageField(upload_to='parttimejobs/users/%Y/%m', null=True, blank=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.APPLICANT)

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



class Employer(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employer')
    company = models.CharField(max_length=255)
    tax_code = models.CharField(max_length=50, unique=True)
    description = models.TextField(null=True, blank=True)
    address = models.CharField(max_length=255, null=True, blank=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return self.company

class EmployerImage(BaseModel):
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='parttimejobs/employers/%Y/%m/')

    def __str__(self):
        return f"Ảnh môi trường làm việc - {self.employer.company}"

class Job(BaseModel):
    title = models.CharField(max_length=100)
    description = models.TextField()
    skills = models.TextField()
    salary = models.CharField(max_length=120)
    working_times = models.CharField(max_length=120)
    location = models.CharField(max_length=255)

    category = models.ForeignKey(JobCategory, on_delete=models.PROTECT, related_name='jobs')
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE, related_name='jobs')

    def __str__(self):
        return self.title


class Application(BaseModel):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Chờ duyệt'
        APPROVED = 'APPROVED', 'Đã duyệt'
        REJECTED = 'REJECTED', 'Từ chối'

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applicants')
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    cv = models.FileField(upload_to='parttimejobs/applications/%Y/%m/', null=True, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    class Meta:
        unique_together = ('job','applicant')

    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"

class Follow(BaseModel):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE, related_name='followers')

    class Meta:
        unique_together = ('applicant','employer')

    def __str__(self):
        return f"{self.applicant.username} follow {self.employer.company}"

class Review(BaseModel):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    reviewed_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviewed_users')
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(null=True, blank=True)

    class Meta:
        unique_together = ('application','reviewer')

    def __str__(self):
        return f"{self.reviewer.username} -> {self.reviewed_user.username} ({self.rating}★)"