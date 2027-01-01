
import gradio as gr
import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from functools import partial

base_dir = Path(__file__).resolve().parent

model_packages = {
    4: joblib.load(
        base_dir / 'Models/water_quality_models_4.joblib'
    ),
    8: joblib.load(
        base_dir / 'Models/water_quality_models_8.joblib'
    )
}

demo_df = pd.read_csv(
    base_dir / 'Results/DuLieu_MinhHoa.csv'
)

bounds_df = pd.read_csv(
    base_dir / 'Results/PhamVi_DacTrung.csv',
    index_col=0
)

feature_labels = {'Ammonia (mg/l)': 'Amoni (mg/L)', 'Biochemical Oxygen Demand (mg/l)': 'BOD (mg/L)', 'Dissolved Oxygen (mg/l)': 'Oxy hòa tan (mg/L)', 'Orthophosphate (mg/l)': 'Orthophosphate (mg/L)', 'pH (ph units)': 'Độ pH', 'Temperature (cel)': 'Nhiệt độ (°C)', 'Nitrogen (mg/l)': 'Nitơ (mg/L)', 'Nitrate (mg/l)': 'Nitrat (mg/L)'}


def predict_water_quality(number, *values):
    package = model_packages[number]
    columns = package['features']

    if any(v is None for v in values):
        raise gr.Error("Vui lòng nhập đầy đủ các thông số!")

    values = np.array(values, dtype=float)

    if not np.isfinite(values).all():
        raise gr.Error("Thông số đầu vào không hợp lệ!")

    warnings = []

    for col, value in zip(columns, values):
        if col == 'pH (ph units)':
            if not 0 <= value <= 14:
                raise gr.Error("Độ pH phải nằm trong khoảng 0 đến 14.")

        elif col != 'Temperature (cel)' and value < 0:
            raise gr.Error(f"{feature_labels[col]} không được âm.")

        minimum = bounds_df.loc[col, 'min']
        maximum = bounds_df.loc[col, 'max']

        if not minimum <= value <= maximum:
            warnings.append(feature_labels[col])

    input_data = pd.DataFrame(
        [values],
        columns=columns
    )

    class_pred = int(
        package['classifier'].predict(input_data)[0]
    )

    wqi_pred = float(
        package['regressor'].predict(input_data)[0]
    )

    wqi_pred = float(np.clip(wqi_pred, 0, 100))

    quality = package['label_names'][class_pred]

    message = "Dữ liệu nằm trong phạm vi huấn luyện."

    if warnings:
        message = "Thông số ngoài phạm vi huấn luyện: " + ", ".join(warnings)

    return quality, round(wqi_pred, 4), message

with gr.Blocks(title="Phân loại và dự đoán chất lượng nước") as app:

    gr.Markdown(
        "# MÔ HÌNH HỌC MÁY CHO PHÂN LOẠI VÀ DỰ ĐOÁN CHẤT LƯỢNG NƯỚC"
    )

    gr.Markdown(
        "Nhập các thông số chất lượng nước để thực hiện phân loại và dự đoán chỉ số WQI."
    )

    for number in [4, 8]:

        with gr.Tab(f"Mô hình {number} đặc trưng"):

            columns = model_packages[number]['features']
            inputs = []

            with gr.Row():

                with gr.Column():

                    gr.Markdown("### Thông số đầu vào")

                    for col in columns:
                        component = gr.Number(
                            label=feature_labels[col],
                            value=float(demo_df.iloc[2][col])
                        )

                        inputs.append(component)

                    predict_btn = gr.Button(
                        "Phân loại và dự đoán",
                        variant="primary"
                    )

                with gr.Column():

                    gr.Markdown("### Kết quả dự đoán")

                    quality_output = gr.Textbox(
                        label="Phân loại chất lượng nước",
                        interactive=False
                    )

                    wqi_output = gr.Number(
                        label="Chỉ số WQI dự đoán",
                        interactive=False
                    )

                    message_output = gr.Textbox(
                        label="Thông báo kiểm tra dữ liệu",
                        interactive=False
                    )

            predict_btn.click(
                fn=partial(predict_water_quality, number),
                inputs=inputs,
                outputs=[
                    quality_output,
                    wqi_output,
                    message_output
                ]
            )

            gr.Examples(
                examples=demo_df[columns].values.tolist(),
                inputs=inputs,
                label="Dữ liệu mẫu kiểm thử"
            )

    gr.Markdown(
        "Kết quả phục vụ nghiên cứu và minh họa mô hình học máy, "
        "không thay thế kết quả quan trắc hoặc chứng nhận chất lượng nước."
    )


if __name__ == '__main__':
    app.launch(
        share=False,
        inbrowser=True,
        server_name='127.0.0.1'
    )
