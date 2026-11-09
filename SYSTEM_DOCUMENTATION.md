# Student Manager — Tài liệu hệ thống

docs-check: lab5-student-manager

Phiên bản: 1.0.0.
Trạng thái: mã nguồn đã triển khai và kiểm thử; còn thiếu review/approve độc lập giữa hai người theo tiêu chí cộng tác của đề.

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
PR #1 thêm sinh viên, #2 tìm kiếm, #3/#4 thực hành conflict README. Hai nhánh README từ cùng commit 7e9a285 sửa cùng dòng; merge B trước rồi tích hợp develop vào A tạo conflict thật. Bản giải quyết giữ Team A & Team B và tạo merge commit hai parent. Nhãn A/B không đại diện cho hai tác giả thật.
Bản ổn định được phát hành bằng merge develop vào main sau kiểm chứng; chỉ xóa feature branch đã merge và giữ lịch sử/PR, không force-push.
12 bài unittest kiểm tra các hành vi hiện có: trường dữ liệu/chuỗi model; thêm vào danh sách rỗng, thêm mã mới, bảo toàn dữ liệu khi trùng; tìm theo tên/mã không phân biệt hoa thường, từ khóa rỗng, không khớp, danh sách rỗng, thứ tự và dữ liệu nguồn; CLI giữ đủ bốn mã, tổng bốn sinh viên và hai kết quả Van.
Hai vòng stress trên bản tích hợp: 1.000/5.000 bản ghi, 100/500 lần thử mã trùng, bảy tình huống tìm và mười lần chạy CLI mỗi vòng, đều đạt. Stress kiểm tra cả dữ liệu, object identity, thứ tự và serialization. Đây là console demo nên không có kiểm tra desktop/mobile.
Ghi chú sau phát hành: mã được nộp dưới dạng source, không ZIP; review kỹ thuật AI được ghi là COMMENTED, không phải APPROVED của người thứ hai. Giới hạn dữ liệu trong bộ nhớ và yêu cầu cộng tác độc lập được công bố trong README.
Mã nguồn được bàn giao qua GitHub; docs/, AGENTS.md, logs/, screenshots/ và ZIP không được đưa lên Git.
