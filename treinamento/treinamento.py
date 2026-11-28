from ultralytics import YOLO

if __name__ == "__main__":

    model = YOLO("yolo26s.pt")

    results = model.train(
        data="treinamento/data.yaml",
        epochs=150,
        imgsz=1024,
        batch=4,
        workers=2,
        patience=50,
        device=0,
    )

    print("[+] Treinamento concluído!")
