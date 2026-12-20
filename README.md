# PlantCare AI — K15 Plant Disease Classification

PlantCare AI is an academic image-classification prototype built with Streamlit and a fine-tuned ResNet18 model. It predicts one of 38 PlantVillage plant health and disease categories from uploaded leaf images.

## Application tabs

### 1. Classifier
- Upload and classify up to 10 JPG, JPEG, or PNG images per batch.
- Preview images before classification.
- Display the predicted category and model confidence.
- Display the top 5 predicted categories for each image.
- CPU inference; a GPU is not required to run the application.

### 2. Dataset & Preprocessing
- PlantVillage dataset overview and final train/validation/test split.
- Explanation of leaf-ID grouping and the overlap audit.
- Sample-based image quality inspection.
- Browse the 38 classification categories.
- Explanation of preprocessing and training-only augmentation.
- Model training configuration and test-set comparison.

## Dataset

### Data sources

The notebook uses two sources for the PlantVillage workflow:

- **RGB image archive:** downloaded from the [spMohanty/PlantVillage-Dataset GitHub repository](https://github.com/spMohanty/PlantVillage-Dataset).
- **Split manifests and leaf grouping metadata:** `color_train.txt`, `color_test.txt`, and `leaf-map.json` are downloaded from the [mohanty/PlantVillage dataset on Hugging Face](https://huggingface.co/datasets/mohanty/PlantVillage).

Therefore, the project does not download all dataset components exclusively from Hugging Face: the RGB image archive comes from the GitHub repository, while the split and leaf-grouping metadata come from Hugging Face.

The project uses 54,305 original RGB PlantVillage images across 38 classes. The notebook's initial manifests contain 43,596 training images and 10,709 test images.

A 10% group-based validation split was created from the training manifest. The notebook then removed samples associated with derived leaf IDs that overlapped with the held-out test groups. The final split used for the experiments was:

| Split | Images |
|---|---:|
| Training | 39,069 |
| Validation | 4,295 |
| Testing | 10,709 |
| **Total used after overlap cleaning** | **54,073** |

The notebook's random sample inspection checked 300 training images: all sampled images were 256 × 256 RGB and no corrupted images were found in that sample. This is a sample-based check, not a full scan of every image.

## Model and held-out test results

The application uses the ResNet18 + Data Augmentation checkpoint.

| Model | Test Accuracy | Macro F1 | Weighted F1 | Test Loss |
|---|---:|---:|---:|---:|
| Baseline CNN | 97.64% | 96.75% | 97.65% | 0.0839 |
| ResNet18 | 98.64% | 97.96% | 98.62% | 0.0430 |
| ResNet18 + Augmentation | **99.08%** | **98.77%** | **99.08%** | **0.0269** |

These metrics apply to the held-out PlantVillage test split. They are not guaranteed performance levels for photographs from uncontrolled field conditions.

## Preprocessing used by the selected model

- Open the image and convert it to RGB.
- Resize to 256 pixels and center-crop to 224 × 224 pixels.
- During training only: random horizontal flip (p=0.5), random vertical flip (p=0.5), random rotation (±15°), and ColorJitter (brightness 0.15, contrast 0.15, saturation 0.10).
- Convert images to PyTorch tensors.
- Normalize using ImageNet mean `(0.485, 0.456, 0.406)` and standard deviation `(0.229, 0.224, 0.225)`.
- Validation and test transforms do not apply random augmentation.

## Project structure

```text
PlantCare_AI/
├── app.py
├── class_names.json
├── requirements.txt
├── README.md
├── .gitignore
├── .gitattributes
├── .streamlit/
│   └── config.toml
├── components/
│   ├── __init__.py
│   ├── ui.py
│   ├── classifier.py
│   └── dataset.py
├── utils/
│   ├── __init__.py
│   ├── constants.py
│   ├── model.py
│   └── prediction.py
├── models/
│   └── resnet18_augmentation_best.pth
└── notebooks/
    └── Plant_Disease_Classification.ipynb
```

## Run locally (Windows)

Open PowerShell in the project root:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

## Git LFS

The model checkpoint is approximately 128 MB, above GitHub's 100 MB per-file limit for regular Git objects. Track `.pth` files with Git LFS:

```bash
git lfs install
git lfs track "*.pth"
git add .gitattributes
git add models/resnet18_augmentation_best.pth
git commit -m "Track model checkpoint with Git LFS"
git push
```

## Live application

The public Streamlit application link can be added here after the final deployment URL is confirmed.

## Limitations

- The model predicts only among its 38 known classes; it is not an open-set plant identifier.
- High softmax confidence does not guarantee a correct prediction.
- Field photographs may differ from PlantVillage images in lighting, background, camera quality, leaf orientation, and disease presentation.
- The application is an educational prototype, not a professional agricultural diagnosis tool.
