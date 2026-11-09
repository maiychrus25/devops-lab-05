# Student Manager

Ứng dụng quản lý sinh viên — DevOps Lab 5.

**Version 1.0.0** — Developed by Team A & Team B.

**Sinh viên:** Nịnh Thanh Khương · **MSSV:** DTC235180104 · **Lớp:** KTPM K22B

Nguồn đề: [Lab 5 — Git Flow & Code Review](https://github.com/PhamThuongBlog/VHBTPM_DevOps_2026/blob/63a647852fcd7572d000ef8ec2a2895692bbd0e5/Labs/B%C3%A0i%205/Lab5_HuongDan.md).

Team A/Team B là nhãn vai trò trong bài tập conflict, được thực hành qua hai clone cục bộ cùng danh tính `maiychrus25`. Chưa có thành viên thứ hai hoặc approve độc lập trên GitHub. Review kỹ thuật AI được ghi dưới dạng comment; không thay thế tiêu chí review giữa hai người của đề.

## Chạy chương trình

Yêu cầu Python 3; ứng dụng chỉ dùng thư viện chuẩn, không cần cài package.

```sh
python3 src/main.py
```

Demo giữ ba sinh viên gốc, thêm `SV004`, hiển thị `Total: 4 students`, rồi tìm `Van` và trả đúng `SV001`, `SV003`.
Đây là console demo theo mẫu đề; dữ liệu nằm trong bộ nhớ và được tạo lại mỗi lần chạy.

## Mã nguồn

| Tệp | Vai trò |
| --- | --- |
| `src/student.py` | `Student`, biểu diễn chuỗi và chuyển sang dictionary bốn trường |
| `src/main.py` | `add_student`, `search_student` và demo |
| `tests/` | 12 bài kiểm thử model, thêm, tìm kiếm và CLI |
| `SYSTEM_DOCUMENTATION.md` | Hợp đồng chức năng, giới hạn và kiểm chứng |

`add_student` thêm vào chính danh sách đầu vào; mã trùng giữ nguyên dữ liệu và thứ tự.
`search_student` tìm substring theo tên hoặc mã, không phân biệt hoa thường và không sửa danh sách gốc. Từ khóa rỗng khớp mọi sinh viên theo ngữ nghĩa của mẫu đề.
Các hàm được định nghĩa trước khối `if __name__ == "__main__"` để demo chạy được.

## Git Flow và conflict

`main` dành cho bản ổn định; `develop` tích hợp tính năng. Các nhánh `feature/*` được tạo từ `develop` và xóa sau khi đã merge; commit và PR vẫn lưu lịch sử.

| PR | Nội dung |
| --- | --- |
| [#1](https://github.com/maiychrus25/devops-lab-05/pull/1) | Thêm sinh viên, chặn mã trùng |
| [#2](https://github.com/maiychrus25/devops-lab-05/pull/2) | Tìm kiếm và tích hợp giữ cả hai tính năng |
| [#3](https://github.com/maiychrus25/devops-lab-05/pull/3) | README vai trò A, giải quyết conflict |
| [#4](https://github.com/maiychrus25/devops-lab-05/pull/4) | README vai trò B, merge trước A |

Hai nhánh README cùng xuất phát từ `7e9a285` và sửa cùng một dòng phiên bản. Sau khi merge B, nhánh A merge `develop` và Git báo conflict thật trong `README.md`. Bản giải quyết giữ dòng `Developed by Team A & Team B`, xóa marker và tạo merge commit hai parent.
Khi tích hợp tính năng, `src/main.py` cũng có conflict thật; bản giải quyết giữ cả hai hàm và cả hai lời gọi demo.

```sh
git log --graph --oneline --all
```

## Kiểm chứng

```sh
make build
make test
make lint
node scripts/check-docs.js
```

Python 3 và Node.js cần có để chạy toàn bộ kiểm chứng. `make build` kiểm tra cú pháp, kết thúc bằng `Build succeeded`; `make test` chạy 12 bài unittest; `make lint` kiểm tra thụt dòng bằng `tabnanny` và đối chiếu tài liệu.

Hai vòng stress đã chạy trên bản tích hợp: 1.000/5.000 sinh viên, 100/500 lần thử mã trùng, bảy trường hợp tìm kiếm và mười lần chạy CLI mỗi vòng. Dữ liệu và thứ tự được giữ nguyên, các kiểm tra đều đạt.

Nộp mã nguồn qua repository này. `docs/`, `AGENTS.md`, `logs/`, `screenshots/`, khóa và ZIP được gitignore; chứng cứ chi tiết giữ cục bộ.
