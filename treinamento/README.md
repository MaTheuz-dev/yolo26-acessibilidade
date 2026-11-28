# Accessibility Object Detection Dataset

## 1. Overview

This dataset was developed to support research on computer vision and the detection of accessibility-related features in public and urban environments.

It contains images representing different accessibility elements, manually annotated with bounding boxes for object detection tasks.

The dataset was assembled from selected images obtained from publicly available datasets and data repositories. The original annotations from the source datasets were not reused. All annotations included in this project were independently created using the MakeSense annotation tool.

## 2. Object Classes

The dataset contains the following nine object classes:

| ID | Class |
|---|---|
| 0 | rampa_acesso |
| 1 | corrimao |
| 2 | vaga_acessivel |
| 3 | rebaixamento_calcada |
| 4 | escada |
| 5 | banheiro_acessivel |
| 6 | piso_tatil |
| 7 | simbolo_acessibilidade |
| 8 | pictograma_orientacao |

## 3. Dataset Structure

The dataset is organized into training and validation subsets.

```text
Accessibility-Dataset/
├── images.zip
├── labels.zip
├── data.yaml
├── README.md
└── SOURCES_AND_LICENSES.md
```

- `images.zip`: Image files organized into training and validation subsets.
- `labels.zip`: YOLO-format bounding-box annotations.
- `data.yaml`: Dataset configuration, including class names and paths.
- `SOURCES_AND_LICENSES.md`: Original sources, attribution information, and licensing details.

## 4. Annotation

All bounding boxes were manually created using MakeSense.

The annotations were exported in YOLO format and organized into training and validation subsets.

The original annotations from the source datasets were not incorporated into this project.

## 5. Dataset Sources

Images were selected from multiple publicly available datasets and repositories.

Detailed information about the original sources, their respective licenses, and attribution requirements is provided in `SOURCES_AND_LICENSES.md`.

## 6. Intended Use

This dataset is intended for academic research and experimentation involving:

- Computer vision;
- Object detection;
- Deep learning;
- Accessibility recognition;
- Assistive technologies;
- Urban accessibility assessment.

## 7. Citation

If you use this dataset in academic work, please cite the dataset's Zenodo record: 10.5281/zenodo.24591261


## 8. Acknowledgements

We acknowledge the original authors and institutions responsible for making the source datasets publicly available.
