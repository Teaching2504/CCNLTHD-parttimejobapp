# -*- coding: utf-8 -*-
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "parttimejobapis.settings")
django.setup()

from django.contrib.auth import get_user_model
from parttimejobs.models import (
    Employer, JobCategory, Job, Application, Follow, Notification, Review
)

User = get_user_model()

admin, created = User.objects.get_or_create(
    username="admin",
    defaults={
        "email": "admin@example.com",
        "role": User.Role.ADMIN,
        "is_staff": True,
        "is_superuser": True,
    },
)
if created:
    admin.set_password("Admin@123")
    admin.save()
elif not admin.is_superuser:
    admin.role = User.Role.ADMIN
    admin.is_staff = True
    admin.is_superuser = True
    admin.save()

employers_data = [
    ("employer01", "Nguyễn", "Văn An", "FPT Software", "0312345601", "Công ty phát triển phần mềm và cung cấp giải pháp chuyển đổi số.", "TP. Thủ Đức, TP. Hồ Chí Minh"),
    ("employer02", "Trần", "Minh Khoa", "Viettel Group", "0312345602", "Doanh nghiệp hoạt động trong lĩnh vực viễn thông và công nghệ số.", "Quận 10, TP. Hồ Chí Minh"),
    ("employer03", "Lê", "Hoàng Nam", "VNPT Technology", "0312345603", "Doanh nghiệp cung cấp dịch vụ viễn thông và giải pháp công nghệ.", "Quận 1, TP. Hồ Chí Minh"),
    ("employer04", "Phạm", "Thu Trang", "Thế Giới Di Động", "0312345604", "Hệ thống bán lẻ thiết bị công nghệ và điện máy.", "Quận Tân Bình, TP. Hồ Chí Minh"),
    ("employer05", "Võ", "Thanh Tùng", "Shopee Việt Nam", "0312345605", "Nền tảng thương mại điện tử kết nối người mua và người bán.", "TP. Thủ Đức, TP. Hồ Chí Minh"),
    ("employer06", "Đặng", "Ngọc Mai", "Grab Việt Nam", "0312345606", "Nền tảng công nghệ cung cấp dịch vụ vận chuyển và giao hàng.", "Quận 7, TP. Hồ Chí Minh"),
    ("employer07", "Bùi", "Quốc Bảo", "CGV Cinemas", "0312345607", "Hệ thống rạp chiếu phim và dịch vụ giải trí.", "Quận 1, TP. Hồ Chí Minh"),
    ("employer08", "Hoàng", "Mỹ Linh", "Highlands Coffee", "0312345608", "Thương hiệu cà phê và thức uống với hệ thống cửa hàng.", "Quận 3, TP. Hồ Chí Minh"),
    ("employer09", "Ngô", "Tuấn Kiệt", "Starbucks Việt Nam", "0312345609", "Thương hiệu cà phê và thức uống quốc tế.", "Quận 1, TP. Hồ Chí Minh"),
    ("employer10", "Dương", "Gia Hân", "KFC Việt Nam", "0312345610", "Hệ thống nhà hàng thức ăn nhanh.", "Quận 5, TP. Hồ Chí Minh"),
]

employers = []
employer_users = []
for username, first_name, last_name, company, tax_code, description, address in employers_data:
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            "first_name": first_name,
            "last_name": last_name,
            "email": f"{username}@example.com",
            "role": User.Role.EMPLOYER,
        },
    )
    if created:
        user.set_password("Employer@123")
    user.first_name = first_name
    user.last_name = last_name
    user.role = User.Role.EMPLOYER
    user.save()

    employer, _ = Employer.objects.update_or_create(
        user=user,
        defaults={
            "company": company,
            "tax_code": tax_code,
            "description": description,
            "address": address,
            "is_approved": True,
        },
    )
    employers.append(employer)
    employer_users.append(user)

applicant_data = [
    ("applicant01", "Trần", "Văn Bình", "applicant01@example.com"),
    ("applicant02", "Lê", "Thị Chi", "applicant02@example.com"),
]
applicants = []
for username, first_name, last_name, email in applicant_data:
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "role": User.Role.APPLICANT,
        },
    )
    if created:
        user.set_password("Applicant@123")
    user.first_name = first_name
    user.last_name = last_name
    user.role = User.Role.APPLICANT
    user.save()
    applicants.append(user)

categories_data = [
    "Công nghệ thông tin",
    "Marketing",
    "Kinh doanh",
    "Thiết kế đồ họa",
    "Giáo dục",
    "Dịch vụ khách hàng",
    "Nhà hàng - Khách sạn",
]
categories = {}
for name in categories_data:
    categories[name], _ = JobCategory.objects.get_or_create(name=name)

jobs_data = [
    ("Thực tập sinh Python Developer", "Phát triển ứng dụng web bằng Python và Django.", "Python, Django, REST API, MySQL, Git", "3.000.000 - 5.000.000 VND/tháng", "Part-time, 4 giờ/ngày", "Quận 1, TP. Hồ Chí Minh", "Công nghệ thông tin"),
    ("Frontend Developer Part-time", "Phát triển giao diện website và tối ưu trải nghiệm người dùng.", "HTML, CSS, JavaScript, ReactJS", "4.000.000 - 6.000.000 VND/tháng", "Part-time, linh hoạt", "Quận 3, TP. Hồ Chí Minh", "Công nghệ thông tin"),
    ("Cộng tác viên nội dung", "Viết bài và hỗ trợ quản lý nội dung mạng xã hội.", "Viết nội dung, Canva, Social Media", "3.000.000 - 4.000.000 VND/tháng", "Linh hoạt", "Làm việc từ xa", "Marketing"),
    ("Nhân viên thiết kế đồ họa", "Thiết kế hình ảnh phục vụ hoạt động truyền thông.", "Photoshop, Illustrator, Figma", "3.000.000 - 5.000.000 VND/tháng", "Part-time, linh hoạt", "Nhà Bè, TP. Hồ Chí Minh", "Thiết kế đồ họa"),
    ("Nhân viên chăm sóc khách hàng", "Tư vấn và hỗ trợ khách hàng qua các kênh trực tuyến.", "Giao tiếp, xử lý tình huống, chăm sóc khách hàng", "25.000 - 30.000 VND/giờ", "Ca sáng hoặc ca chiều", "Quận 1, TP. Hồ Chí Minh", "Dịch vụ khách hàng"),
    ("Trợ giảng tiếng Anh", "Hỗ trợ giáo viên và hướng dẫn học viên trong lớp.", "Tiếng Anh, giao tiếp, thuyết trình", "35.000 - 50.000 VND/giờ", "Buổi tối", "Quận 7, TP. Hồ Chí Minh", "Giáo dục"),
    ("Nhân viên phục vụ", "Đón tiếp khách và phục vụ tại cửa hàng.", "Giao tiếp, làm việc nhóm", "25.000 - 30.000 VND/giờ", "Theo ca", "Quận 3, TP. Hồ Chí Minh", "Nhà hàng - Khách sạn"),
    ("Nhân viên bán hàng", "Tư vấn sản phẩm và hỗ trợ khách hàng tại cửa hàng.", "Tư vấn, bán hàng, giao tiếp", "4.000.000 - 6.000.000 VND/tháng", "Theo ca", "Quận Tân Bình, TP. Hồ Chí Minh", "Kinh doanh"),
    ("Thực tập sinh Digital Marketing", "Hỗ trợ triển khai các chiến dịch tiếp thị trực tuyến.", "SEO, quảng cáo, phân tích dữ liệu", "3.000.000 - 5.000.000 VND/tháng", "Part-time", "TP. Thủ Đức, TP. Hồ Chí Minh", "Marketing"),
    ("Nhân viên thu ngân", "Thực hiện thanh toán và hỗ trợ khách hàng tại quầy.", "Cẩn thận, giao tiếp, tin học văn phòng", "25.000 - 30.000 VND/giờ", "Theo ca", "Quận 5, TP. Hồ Chí Minh", "Dịch vụ khách hàng"),
]

jobs = []
for index, data in enumerate(jobs_data):
    title, description, skills, salary, working_times, location, category_name = data
    job, _ = Job.objects.get_or_create(
        title=title,
        employer=employers[index],
        defaults={
            "description": description,
            "skills": skills,
            "salary": salary,
            "working_times": working_times,
            "location": location,
            "category": categories[category_name],
        },
    )
    jobs.append(job)

application1, _ = Application.objects.get_or_create(
    job=jobs[0], applicant=applicants[0],
    defaults={"status": Application.Status.APPROVED},
)
application2, _ = Application.objects.get_or_create(
    job=jobs[1], applicant=applicants[1],
    defaults={"status": Application.Status.PENDING},
)

Follow.objects.get_or_create(applicant=applicants[0], employer=employers[0])
Follow.objects.get_or_create(applicant=applicants[1], employer=employers[1])

Notification.objects.get_or_create(
    recipient=applicants[0],
    subject="Đơn ứng tuyển đã được duyệt",
    defaults={
        "notification_type": Notification.Type.APPLICATION_STATUS,
        "message": "Chúc mừng! Đơn ứng tuyển Python Developer của bạn đã được chấp thuận.",
        "email_status": Notification.EmailStatus.PENDING,
    },
)
Notification.objects.get_or_create(
    recipient=applicants[1],
    subject="Đã tiếp nhận đơn ứng tuyển",
    defaults={
        "notification_type": Notification.Type.APPLICATION,
        "message": "Đơn ứng tuyển Frontend Developer của bạn đã được tiếp nhận và đang chờ xét duyệt.",
        "email_status": Notification.EmailStatus.PENDING,
    },
)
Notification.objects.get_or_create(
    recipient=employer_users[1],
    subject="Có ứng viên mới ứng tuyển",
    defaults={
        "notification_type": Notification.Type.APPLICATION,
        "message": "Bạn có đơn ứng tuyển mới cho vị trí Frontend Developer.",
        "email_status": Notification.EmailStatus.PENDING,
    },
)

Review.objects.get_or_create(
    application=application1,
    reviewer=employer_users[0],
    defaults={
        "reviewed_user": applicants[0],
        "rating": 5,
        "comment": "Ứng viên có thái độ tốt và kiến thức chuyên môn phù hợp.",
    },
)

print("\nSAMPLE DATA CREATED")
print(f"Users: {User.objects.count()}")
print(f"Employers: {Employer.objects.count()}")
print(f"Categories: {JobCategory.objects.count()}")
print(f"Jobs: {Job.objects.count()}")
print(f"Applications: {Application.objects.count()}")
print(f"Follows: {Follow.objects.count()}")
print(f"Notifications: {Notification.objects.count()}")
print(f"Reviews: {Review.objects.count()}")
