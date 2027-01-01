# Hướng dẫn cài đặt và sử dụng

## 1. Yêu cầu môi trường

- Hệ điều hành Windows 10 hoặc Windows 11.
- Python 3.13.18.
- Visual Studio Code.
- Các thư viện trong file requirements.txt.

## 2. Cài đặt ứng dụng

Mở Terminal tại thư mục gốc của dự án.

Di chuyển đến thư mục ứng dụng:

```bash
cd scr/UngDung_ChatLuongNuoc
```

Tạo môi trường ảo:

```bash
python -m venv .venv
```

Cài đặt các thư viện:

```bash
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Khởi chạy ứng dụng

```bash
.\.venv\Scripts\python.exe app.py
```

Truy cập đường dẫn được hiển thị trong Terminal.

## 4. Sử dụng ứng dụng

1. Chọn mô hình 4 hoặc 8 đặc trưng.
2. Nhập các thông số chất lượng nước.
3. Nhấn nút Phân loại và dự đoán.
4. Xem kết quả phân loại và chỉ số WQI dự đoán.
5. Chọn tab Đánh giá mô hình để xem kết quả thực nghiệm.

## 5. Kiểm thử

Sử dụng dữ liệu mẫu có sẵn trên giao diện ứng dụng để kiểm tra kết quả dự đoán và chức năng kiểm tra dữ liệu đầu vào.