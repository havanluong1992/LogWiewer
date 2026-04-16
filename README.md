# 🚀 AI Log File Splitter (AxB)

Ứng dụng AI chuyên dụng để xử lý các file log công nghiệp. Tự động nhận diện các cột chứa dữ liệu kích thước dạng chuỗi (ví dụ: `0.064x0.06;`) và tách chúng thành hai cột giá trị số riêng biệt.

## 📌 Chức năng chính
- **Tự động quét toàn bộ bảng:** Không cần chọn cột thủ công, AI tự tìm các ô có chứa ký tự `x`.
- **Làm sạch dữ liệu:** Tự động loại bỏ các ký tự thừa như dấu chấm phẩy `;` hoặc khoảng trắng.
- **Tách dữ liệu:** Chia giá trị `axb` thành cột `_X` và cột `_Y`.
- **Xuất file:** Hỗ trợ xuất dữ liệu đã xử lý sang định dạng Excel (`.xlsx`).

## 📁 Cấu trúc thư mục
1. `app.py`: Mã nguồn Python xử lý logic và giao diện web.
2. `Chay_App.cmd`: File thực thi nhanh trên Windows (không cần gõ lệnh).
3. `README.md`: Hướng dẫn sử dụng này.

## 🛠 Yêu cầu hệ thống
- Đã cài đặt **Python 3.8+** (Lưu ý tích chọn "Add Python to PATH" khi cài đặt Python).

## 🚀 Hướng dẫn sử dụng nhanh

### Cách 1: Sử dụng file .cmd (Khuyên dùng)
1. Để các file `app.py` và `Chay_App.cmd` vào cùng một thư mục.
2. Click đúp chuột vào file **`Chay_App.cmd`**.
3. Chờ trong giây lát để hệ thống tự cài đặt thư viện và mở trình duyệt web.

### Cách 2: Chạy thủ công bằng lệnh
Nếu bạn muốn chạy bằng tay, hãy mở CMD tại thư mục chứa file và gõ:
```bash
pip install streamlit pandas xlsxwriter openpyxl
streamlit run app.py
```
