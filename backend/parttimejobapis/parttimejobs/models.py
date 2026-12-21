from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator, FileExtensionValidator
from django.db import models
from cloudinary.models import CloudinaryField

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Quản trị viên'
        EMPLOYER = 'EMPLOYER', 'Nhà tuyển dụng'
        APPLICANT = 'APPLICANT', 'Ứng viên'
    avatar = CloudinaryField(null=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.APPLICANT)

class BaseModel(models.Model):
    active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    updated_date = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        abstract = True
        ordering = ['-id']

class ApplicantCV(BaseModel):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cvs')
    title = models.CharField(max_length=150)
    file = models.FileField(upload_to='parttimejobs/cvs/%Y/%m/', validators=[FileExtensionValidator(['pdf'])])
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.applicant.username} - {self.title}"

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
    image = CloudinaryField(null=True)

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
    cv = models.ForeignKey(ApplicantCV, on_delete=models.SET_NULL, null=True, blank=True, related_name='applications')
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

class Notification(BaseModel):
    class Type(models.TextChoices):
        APPLICATION = 'APPLICATION', 'Thông báo ứng tuyển'
        APPLICATION_STATUS = 'APPLICATION_STATUS', 'Cập nhật trạng thái ứng tuyển'
        REVIEW = 'REVIEW', 'Đánh giá'
        FOLLOW = 'FOLLOW', 'Theo dõi'
        SYSTEM = 'SYSTEM', 'Thông báo hệ thống'

    class EmailStatus(models.TextChoices):
        PENDING = 'PENDING', 'Chờ gửi'
        SENT = 'SENT', 'Đã gửi'
        FAILED = 'FAILED', 'Gửi thất bại'

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=30, choices=Type.choices, default=Type.SYSTEM)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    email_status = models.CharField(max_length=10, choices=EmailStatus.choices, default=EmailStatus.PENDING)
    error_message = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.subject} - {self.recipient.email}"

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