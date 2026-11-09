# Student Manager — Tài liệu hệ thống

docs-check: lab5-student-manager

Phiên bản: 1.0.0.
Trạng thái: đang thực hành; chưa hoàn tất workflow GitHub và review.

## Phạm vi

Nguồn đề: PhamThuongBlog/VHBTPM_DevOps_2026, commit 63a647852fcd7572d000ef8ec2a2895692bbd0e5, Labs/Bài 5/Lab5_HuongDan.md.
Ứng dụng console Python, dùng thư viện chuẩn, dữ liệu trong bộ nhớ. Không có database, mạng hoặc giao diện web.
Repository có main cho bản ổn định, develop để tích hợp, feature/* cho chức năng và bài tập conflict. Không force-push, không giả danh người khác.
Chế độ cộng tác đang chờ xác nhận. Chỉ có GitHub maiychrus25 được xác thực; chưa có review/approve độc lập từ người thứ hai.

## Student model

Trạng thái: đã triển khai và kiểm thử.
`src/student.py` có Student(student_id, name, age, grade), __str__ và to_dict theo mẫu đề.
to_dict trả đủ bốn trường tiếng Anh; không thay đổi tên public API hoặc tự thêm ràng buộc dữ liệu ngoài đề.
`tests/test_student.py` xác nhận các trường, biểu diễn chuỗi và dữ liệu gốc được giữ nguyên.

## Console entry point

Trạng thái: đã triển khai và kiểm thử; hiển thị ba sinh viên gốc.
`src/main.py` sẽ hiển thị danh sách sinh viên mẫu theo đề.
Các function phải được định nghĩa trước khối if __name__ == '__main__' để tránh lỗi gọi trước định nghĩa.

## Thêm sinh viên — add_student

Trạng thái: chưa triển khai.
Hợp đồng theo đề: thêm một Student khi mã chưa tồn tại; mã trùng giữ nguyên danh sách và trả lại chính danh sách đó.
Duy trì thứ tự và dữ liệu các sinh viên đã có; không thêm persistence hoặc tương tác ngoài phạm vi bài.

## Tìm kiếm — search_student

Trạng thái: đã triển khai và kiểm thử trên feature/search-student.
Hợp đồng theo đề: tìm substring trên tên hoặc mã, không phân biệt hoa thường; trả danh sách khớp và không thay đổi dữ liệu nguồn.
Từ khóa rỗng giữ ngữ nghĩa substring của mẫu: khớp mọi sinh viên; không khớp thì trả danh sách rỗng.

## Kiểm chứng và bàn giao

make build kiểm tra cú pháp Python và kết thúc bằng Build succeeded; make test dùng unittest; make lint dùng tabnanny và node scripts/check-docs.js.
Hai vòng stress, PR, merge conflict và trạng thái nhánh sẽ được bổ sung từ thao tác thật.
Mã nguồn được bàn giao qua GitHub; docs/, AGENTS.md, logs/, screenshots/ và ZIP không được đưa lên Git.
