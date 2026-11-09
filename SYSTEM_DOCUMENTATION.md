# Student Manager — Tài liệu hệ thống

docs-check: lab5-student-manager

Phiên bản: 1.0.0.
Trạng thái: đang thực hành; chưa hoàn tất workflow GitHub và review.

## Phạm vi

Nguồn đề: PhamThuongBlog/VHBTPM_DevOps_2026, commit 63a647852fcd7572d000ef8ec2a2895692bbd0e5, Labs/Bài 5/Lab5_HuongDan.md.
Ứng dụng console Python, dùng thư viện chuẩn, dữ liệu trong bộ nhớ. Không có database, mạng hoặc giao diện web.
Repository có main cho bản ổn định, develop để tích hợp, feature/* cho chức năng và bài tập conflict. Không force-push, không giả danh người khác.
Dev A/Dev B là vai trò thực hành qua hai clone cục bộ, cùng danh tính GitHub maiychrus25. Review kỹ thuật AI không phải approve của người thứ hai; tiêu chí cộng tác và approve độc lập của đề chưa được đáp ứng.

## Student model

Trạng thái: đã triển khai và kiểm thử.
`src/student.py` có Student(student_id, name, age, grade), __str__ và to_dict theo mẫu đề.
to_dict trả đủ bốn trường tiếng Anh; không thay đổi tên public API hoặc tự thêm ràng buộc dữ liệu ngoài đề.
`tests/test_student.py` xác nhận các trường, biểu diễn chuỗi và dữ liệu gốc được giữ nguyên.

## Console entry point

Trạng thái: đã tích hợp; giữ ba sinh viên gốc, thêm SV004 và tìm kiếm "Van".
`src/main.py` hiển thị tổng bốn sinh viên và đúng hai kết quả tìm kiếm theo đề.
Các function phải được định nghĩa trước khối if __name__ == '__main__' để tránh lỗi gọi trước định nghĩa.

## Thêm sinh viên — add_student

Trạng thái: đã triển khai và tích hợp từ feature/add-student.
Hợp đồng theo đề: thêm một Student khi mã chưa tồn tại; mã trùng giữ nguyên danh sách và trả lại chính danh sách đó.
Duy trì thứ tự và dữ liệu các sinh viên đã có; không thêm persistence hoặc tương tác ngoài phạm vi bài.

## Tìm kiếm — search_student

Trạng thái: đã triển khai và tích hợp từ feature/search-student.
Hợp đồng theo đề: tìm substring trên tên hoặc mã, không phân biệt hoa thường; trả danh sách khớp và không thay đổi dữ liệu nguồn.
Từ khóa rỗng giữ ngữ nghĩa substring của mẫu: khớp mọi sinh viên; không khớp thì trả danh sách rỗng.

## Kiểm chứng và bàn giao

make build kiểm tra cú pháp Python và kết thúc bằng Build succeeded; make test dùng unittest; make lint dùng tabnanny và node scripts/check-docs.js.
Khi tích hợp, src/main.py có conflict thật vì hai nhánh thêm function cùng vị trí. Bản giải quyết giữ cả hai function và cả hai lời gọi demo; test CLI kiểm tra bốn mã, tổng bốn sinh viên và hai kết quả "Van".
Hai vòng stress, PR, merge conflict và trạng thái nhánh sẽ được bổ sung từ thao tác thật.
Mã nguồn được bàn giao qua GitHub; docs/, AGENTS.md, logs/, screenshots/ và ZIP không được đưa lên Git.
