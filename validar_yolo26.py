from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("runs/detect/yolo26s-1024/weights/best.pt")
    model.val(
        data="treinamento/data.yaml",
        split="val",
        imgsz=1024,
        batch=4,
        conf=0.001,
        plots=False,
    )