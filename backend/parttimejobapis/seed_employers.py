import os
import sys
import django

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "parttimejobapis.settings")
django.setup()

from django.contrib.auth import get_user_model
from parttimejobs.models import Employer

User = get_user_model()

EMPLOYERS_DATA = [
    {
        "username": "hr_highlands",
        "email": "tuyendung@highlandscoffee.com.vn",
        "first_name": "Minh",
        "last_name": "Nguyễn",
        "company": "Công ty CP Dịch vụ Cà phê Cao Nguyên (Highlands Coffee)",
        "tax_code": "0309965814",
        "description": "Chuỗi cửa hàng cà phê hàng đầu Việt Nam, chuyên tuyển dụng nhân viên pha chế và phục vụ bán thời gian cho sinh viên.",
        "address": "135/37/50 Nguyễn Hữu Cảnh, Phường 22, Quận Bình Thạnh, TP.HCM",
    },
    {
        "username": "hr_thecoffeehouse",
        "email": "jobs@thecoffeehouse.vn",
        "first_name": "Lan",
        "last_name": "Trần",
        "company": "Công ty CP Thương mại Dịch vụ Trà Cà Phê VN (The Coffee House)",
        "tax_code": "0312867172",
        "description": "Hệ thống quán cà phê hiện đại với môi trường làm việc trẻ trung, linh hoạt ca làm việc theo lịch học.",
        "address": "86-88 Cao Thắng, Phường 4, Quận 3, TP.HCM",
    },
    {
        "username": "hr_circlek",
        "email": "recruitment@circlek.com.vn",
        "first_name": "Hoàng",
        "last_name": "Lê",
        "company": "Công ty TNHH Vòng Tròn Đỏ (Circle K Việt Nam)",
        "tax_code": "0306182043",
        "description": "Chuỗi cửa hàng tiện lợi mở cửa 24/7, tuyển dụng nhân viên bán hàng ca ngày và ca đêm tại các quận trung tâm.",
        "address": "160 Bùi Thị Xuân, Phường Phạm Ngũ Lão, Quận 1, TP.HCM",
    },
    {
        "username": "hr_gs25",
        "email": "hr@gs25.com.vn",
        "first_name": "Thảo",
        "last_name": "Phạm",
        "company": "Công ty TNHH GS25 Việt Nam",
        "tax_code": "0314842101",
        "description": "Chuỗi cửa hàng tiện lợi đến từ Hàn Quốc, nhiều cơ hội phát triển lên cửa hàng trưởng cho nhân viên part-time.",
        "address": "138-142 Hai Bà Trưng, Phường Đa Kao, Quận 1, TP.HCM",
    },
    {
        "username": "hr_cgv",
        "email": "talent@cj.net",
        "first_name": "Tuấn",
        "last_name": "Đặng",
        "company": "Công ty TNHH CJ CGV Việt Nam",
        "tax_code": "0303675393",
        "description": "Cụm rạp chiếu phim lớn nhất Việt Nam, tuyển dụng nhân viên soát vé, bán bắp nước làm việc cuối tuần và buổi tối.",
        "address": "Tầng 2, Rivera Park Saigon, 7/28 Thành Thái, Phường 14, Quận 10, TP.HCM",
    },
    {
        "username": "hr_uniqlo",
        "email": "career@uniqlo.vn",
        "first_name": "Hương",
        "last_name": "Vũ",
        "company": "Công ty TNHH UNIQLO Việt Nam",
        "tax_code": "0315304731",
        "description": "Thương hiệu bán lẻ thời trang toàn cầu từ Nhật Bản với quy trình đào tạo chuyên nghiệp và chế độ đãi ngộ tốt.",
        "address": "Tầng 26, Tòa nhà Viettel, 285 Cách Mạng Tháng Tám, Quận 10, TP.HCM",
    },
    {
        "username": "hr_bachhoaxanh",
        "email": "tuyendung@bachhoaxanh.com",
        "first_name": "Dũng",
        "last_name": "Bùi",
        "company": "Công ty CP Thương mại Bách Hóa Xanh",
        "tax_code": "0310471746",
        "description": "Chuỗi siêu thị mini chuyên thực phẩm tươi sống và nhu yếu phẩm, tuyển dụng nhân viên kho và thu ngân theo ca.",
        "address": "128 Trần Quang Khải, Phường Tân Định, Quận 1, TP.HCM",
    },
    {
        "username": "hr_hadilao",
        "email": "hr.vn@haidilao.com",
        "first_name": "Linh",
        "last_name": "Đỗ",
        "company": "Công ty TNHH Haidilao Vietnam Holdings",
        "tax_code": "0315421899",
        "description": "Hệ thống nhà hàng lẩu nổi tiếng với dịch vụ khách hàng xuất sắc, mức lương theo giờ cạnh tranh và phụ cấp bữa ăn.",
        "address": "Tầng B1, Vincom Center Đồng Khởi, 72 Lê Thánh Tôn, Quận 1, TP.HCM",
    },
    {
        "username": "hr_ila",
        "email": "recruitment@ilavietnam.edu.vn",
        "first_name": "Vy",
        "last_name": "Ngô",
        "company": "Công ty TNHH Giáo dục ILA Việt Nam",
        "tax_code": "0309944854",
        "description": "Trung tâm đào tạo Anh ngữ quốc tế, tuyển dụng trợ giảng (Teaching Assistant) part-time cho các lớp thiếu nhi.",
        "address": "146 Nguyễn Đình Chiểu, Phường Võ Thị Sáu, Quận 3, TP.HCM",
    },
    {
        "username": "hr_ghn",
        "email": "tuyendung@ghn.vn",
        "first_name": "Khang",
        "last_name": "Võ",
        "company": "Công ty CP Dịch vụ Giao Hàng Nhanh (GHN)",
        "tax_code": "0311907295",
        "description": "Đơn vị vận chuyển thương mại điện tử hàng đầu, tuyển nhân viên phân loại hàng hóa kho theo ca linh hoạt.",
        "address": "Tầng 3, Tòa nhà Rivera Park, 7/28 Thành Thái, Quận 10, TP.HCM",
    },
]


def seed_employers():
    created_count = 0
    for item in EMPLOYERS_DATA:
        user, u_created = User.objects.get_or_create(
            username=item["username"],
            defaults={
                "email": item["email"],
                "first_name": item["first_name"],
                "last_name": item["last_name"],
                "is_active": True,
            },
        )
        if u_created:
            user.set_password("123456")
            user.save()

        _, e_created = Employer.objects.get_or_create(
            tax_code=item["tax_code"],
            defaults={
                "user": user,
                "company": item["company"],
                "description": item["description"],
                "address": item["address"],
                "is_active": True,
            },
        )
        if e_created:
            created_count += 1

    print(f"Đã tạo thành công {created_count} nhà tuyển dụng mới!")


if __name__ == "__main__":
    seed_employers()