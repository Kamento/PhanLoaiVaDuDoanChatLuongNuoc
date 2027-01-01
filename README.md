# MÔ HÌNH HỌC MÁY CHO PHÂN LOẠI VÀ DỰ ĐOÁN CHẤT LƯỢNG NƯỚC

## 1. Thông tin đồ án

- Trường: Đại học Trà Vinh.
- Ngành: Công nghệ thông tin.
- Sinh viên thực hiện: Phạm Trung Hoàng.
- Mã số sinh viên: 110123100.
- Lớp: DA23TTB.
- Giảng viên hướng dẫn: ThS. Ngô Thanh Huy.
- Email: hoangphamtrung123tv@gmail.com.
- Số điện thoại: 0365727882.

## 2. Giới thiệu đề tài

Đề tài nghiên cứu và xây dựng các mô hình học máy phục vụ phân loại chất lượng nước theo 5 mức và dự đoán chỉ số chất lượng nước WQI dựa trên các thông số quan trắc.

Nghiên cứu thực hiện so sánh mô hình sử dụng 8 đặc trưng và mô hình rút gọn sử dụng 4 đặc trưng. Các mô hình sau khi huấn luyện được tích hợp vào ứng dụng hỗ trợ phân loại và dự đoán chất lượng nước.

## 3. Mục tiêu nghiên cứu

- Khảo sát, phân tích và tiền xử lý dữ liệu.
- Xây dựng và đánh giá các mô hình học máy.
- Phân loại chất lượng nước theo 5 mức.
- Dự đoán chỉ số chất lượng nước WQI.
- Lựa chọn và giảm số lượng đặc trưng đầu vào.
- Xây dựng ứng dụng hỗ trợ phân loại và dự đoán.

## 4. Các đặc trưng sử dụng

| STT | Đặc trưng | Mô hình 4 đặc trưng | Mô hình 8 đặc trưng |
|---|---|---|---|
| 1 | Orthophosphate | Có | Có |
| 2 | Amoni | Có | Có |
| 3 | BOD | Có | Có |
| 4 | pH | Có | Có |
| 5 | Nitơ tổng | Không | Có |
| 6 | Nhiệt độ | Không | Có |
| 7 | Oxy hòa tan (DO) | Không | Có |
| 8 | Nitrat | Không | Có |

## 5. Công nghệ sử dụng

- Python.
- Google Colab.
- Google Drive.
- Pandas và NumPy.
- Matplotlib và Seaborn.
- Scikit-learn.
- XGBoost và LightGBM.
- Joblib.
- Gradio.
- Visual Studio Code.

## 6. Cấu trúc dự án

| Thư mục | Nội dung |
|---|---|
| setup | Hướng dẫn cài đặt và sử dụng |
| scr/Dataset | Dữ liệu nghiên cứu |
| scr/Models | Các mô hình đã huấn luyện |
| scr/Notebook | Mã nguồn phân tích và huấn luyện |
| scr/Results | Kết quả thực nghiệm |
| scr/UngDung_ChatLuongNuoc | Mã nguồn ứng dụng |
| progress-report | Báo cáo tiến độ |
| thesis/doc | Báo cáo định dạng Word |
| thesis/pdf | Báo cáo định dạng PDF |

## 7. Hướng dẫn cài đặt và sử dụng

Yêu cầu môi trường: Python 3.13.

Mở Terminal tại thư mục gốc của dự án.

```powershell
cd scr/UngDung_ChatLuongNuoc
```

Tạo môi trường ảo:

```powershell
python -m venv .venv
```

Cài đặt thư viện:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Khởi chạy ứng dụng:

```powershell
.\.venv\Scripts\python.exe app.py
```

Truy cập đường dẫn được hiển thị trong Terminal để sử dụng ứng dụng.

Xem hướng dẫn chi tiết tại [setup](setup/README.md).

## 8. Bộ dữ liệu

Bộ dữ liệu nghiên cứu được tổng hợp từ dữ liệu chất lượng nước của Canada, Trung Quốc, Anh, Ireland và Hoa Kỳ.

Các tệp dữ liệu có dung lượng lớn được lưu trữ trên Google Drive.

[Tải bộ dữ liệu đầy đủ](https://drive.google.com/drive/folders/1ILf_B-SrFaL9Y6PIlMTTZ_OtxLwga0Yk?usp=drive_link)

## 9. Kết quả thực nghiệm

| Bộ đặc trưng | Accuracy | F1-score Macro | MAE | RMSE | R² |
|---|---:|---:|---:|---:|---:|
| 8 đặc trưng | 99.820% | 0.995925 | 0.129561 | 0.352424 | 0.999586 |
| 4 đặc trưng | 93.749% | 0.945138 | 0.627990 | 1.740280 | 0.989900 |

### Ma trận nhầm lẫn

![Ma trận nhầm lẫn](scr/Results/MaTran_NhamLan.png)

### So sánh WQI thực tế và WQI dự đoán

![So sánh WQI](scr/Results/SoSanh_WQI.png)

## 10. Báo cáo đồ án

- [Báo cáo Word](thesis/doc/BaoCao_DoAnChuyenNganh_PhamTrungHoang.docx)
- [Báo cáo PDF](thesis/pdf/BaoCao_DoAnChuyenNganh_PhamTrungHoang.pdf)
- [Báo cáo tiến độ](progress-report/)

## 11. Phạm vi sử dụng

Ứng dụng phục vụ mục đích học tập và nghiên cứu. Kết quả dự đoán mang tính tham khảo, không thay thế kết quả kiểm định chất lượng nước thực tế.