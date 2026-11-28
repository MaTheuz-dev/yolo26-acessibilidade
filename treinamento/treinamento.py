from rfdetr import RFDETRNano

if __name__ == "__main__":

    model = RFDETRNano()

    model.train(
        dataset_dir="/home/mathz/Documentos/codes/Python/YOLO/yolo11-video/treinamento",

        epochs=150,
        batch_size=2,
        grad_accum_steps=2,

        resolution=560,

        device="cuda",

        gradient_checkpointing=True,

        early_stopping=True,
        early_stopping_patience=50,

        output_dir="resultados/rfdetr-nano",

    )

    print("Treinamento concluído!")
