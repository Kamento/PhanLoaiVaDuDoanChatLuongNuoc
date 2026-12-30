# MÔ HÌNH HỌC MÁY CHO PHÂN LOẠI VÀ DỰ ĐOÁN CHẤT LƯỢNG NƯỚC

## 1. Giới thiệu đề tài

Đây là đồ án chuyên ngành Công nghệ thông tin tại Trường Đại học Trà Vinh.

Đề tài tập trung nghiên cứu và xây dựng các mô hình học máy để phân loại chất lượng nước và dự đoán chỉ số chất lượng nước (WQI). Kết quả được tích hợp vào ứng dụng có giao diện trực quan, giúp người dùng dễ dàng nhập thông số và xem kết quả dự đoán.

## 2. Mục tiêu đề tài

- Khảo sát và phân tích dữ liệu chất lượng nước.
- Tiền xử lý dữ liệu.
- Xây dựng và đánh giá các mô hình học máy.
- Phân loại chất lượng nước theo 5 mức.
- Dự đoán chỉ số chất lượng nước WQI.
- So sánh mô hình sử dụng 4 và 8 đặc trưng.
- Xây dựng ứng dụng hỗ trợ dự đoán chất lượng nước.

## 3. Các thông số chất lượng nước

1. Orthophosphate.
2. Amoni.
3. Nhu cầu oxy sinh hóa (BOD).
4. pH.
5. Nitơ tổng.
6. Nhiệt độ.
7. Oxy hòa tan (DO).
8. Nitrat.

## 4. Công nghệ sử dụng

- Python.
- Google Colab.
- Google Drive.
- Pandas.
- NumPy.
- Matplotlib.
- Scikit-learn.
- Joblib.
- Gradio.

## 5. Cấu trúc dự án

| Thư mục | Nội dung |
|---|---|
| Dataset | Bộ dữ liệu chất lượng nước |
| Models | Các mô hình học máy đã huấn luyện |
| Notebook | Mã nguồn phân tích và xây dựng mô hình |
| Results | Kết quả thực nghiệm và đánh giá |
| UngDung_ChatLuongNuoc | Mã nguồn ứng dụng dự đoán |

## 6. Hướng dẫn cài đặt và sử dụng

### Yêu cầu môi trường

- Python 3.13.18.
- Các thư viện trong file requirements.txt.

### Bước 1: Mở thư mục ứng dụng

```bash
cd UngDung_ChatLuongNuoc
```

### Bước 2: Cài đặt thư viện

```bash
python -m pip install -r requirements.txt
```

### Bước 3: Khởi chạy ứng dụng

```bash
python app.py
```

### Bước 4: Sử dụng ứng dụng

- Mở đường dẫn được hiển thị trong Terminal.
- Lựa chọn mô hình sử dụng 4 hoặc 8 đặc trưng.
- Nhập các thông số chất lượng nước.
- Thực hiện dự đoán và xem kết quả.

## 7. Bộ dữ liệu

Bộ dữ liệu gồm dữ liệu tổng hợp và dữ liệu chất lượng nước từ 5 quốc gia:

- Canada.
- Trung Quốc.
- Anh.
- Ireland.
- Hoa Kỳ.

Một số file dữ liệu có dung lượng lớn nên không được lưu trực tiếp trên GitHub.

Đường dẫn tải bộ dữ liệu đầy đủ: [Google Drive] https://drive.google.com/drive/folders/1ILf_B-SrFaL9Y6PIlMTTZ_OtxLwga0Yk?usp=drive_link

## 8. Kết quả thực nghiệm

Các kết quả đánh giá mô hình được lưu trong thư mục Results, bao gồm:

- Kết quả phân loại.
- Kết quả hồi quy.
- Ma trận nhầm lẫn.
- Độ quan trọng của đặc trưng.
- So sánh các mô hình học máy.
- Kết quả kiểm thử ứng dụng.

### Ma trận nhầm lẫn

![Ma trận nhầm lẫn](Results/MaTran_NhamLan.png)

### Kết quả dự đoán WQI

![So sánh WQI](Results/SoSanh_WQI.png)

## 9. Phạm vi sử dụng

Ứng dụng được xây dựng phục vụ mục đích học tập và nghiên cứu. Kết quả dự đoán mang tính tham khảo, không thay thế kết quả kiểm định chất lượng nước thực tế.
