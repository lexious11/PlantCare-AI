# PlantCare AI — K15 Plant Disease Classification

PlantCare AI is an academic image-classification prototype built with Streamlit and a fine-tuned ResNet18 model. It predicts one of 38 PlantVillage plant health and disease categories from uploaded leaf images.

## Features

- Upload and classify up to 10 JPG, JPEG, or PNG images per batch.
- Preview uploaded images before classification.
- Display the predicted category and model confidence.
- Display the top 5 predicted categories for each image.
- CPU inference; a GPU is not required.
- Modular Python project structure separating the app flow, UI, model loading, and prediction logic.

## Model and evaluation

- Architecture: ResNet18
- Training approach: transfer learning / fine-tuning with data augmentation
- Dataset: PlantVillage
- Output classes: 38
- Held-out test accuracy: **99.08%**
- Macro F1-score: **98.77%**
- Weighted F1-score: **99.08%**

These metrics are from the project's held-out PlantVillage test split. They should not be interpreted as guaranteed performance on field photographs. Differences in lighting, background, camera quality, leaf position, and real-world disease appearance can affect predictions.

## Project structure

```text
PlantCare_AI/
├── app.py
├── class_names.json
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── components/
│   ├── __init__.py
│   └── ui.py
├── utils/
│   ├── __init__.py
│   ├── constants.py
│   ├── model.py
│   └── prediction.py
└── models/
    └── resnet18_augmentation_best.pth
```

## Run locally (Windows)

Open PowerShell in the project root:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\\Scripts\\activate.bat
```

Then open the local URL shown in the terminal, usually `http://localhost:8501`.

## Model checkpoint and GitHub

The model checkpoint is approximately 128 MB, which is larger than GitHub's 100 MB per-file limit for regular Git files. Do not try to push it as a normal Git object.

Use Git Large File Storage (Git LFS) for the checkpoint:

```bash
git lfs install
git lfs track "*.pth"
git add .gitattributes
git add models/resnet18_augmentation_best.pth
git commit -m "Add trained ResNet18 checkpoint with Git LFS"
```

Make sure Git LFS is installed on the computer before adding and pushing the model. If Git LFS is unavailable in the deployment environment, host the checkpoint using an appropriate external model-storage option and update the model-loading path accordingly.

## Notes and limitations

- `app.py` coordinates the application. UI styling and page components are in `components/ui.py`.
- Model loading is handled in `utils/model.py`; image decoding and classification are in `utils/prediction.py`.
- Class order is checked against the checkpoint metadata when available.
- The application is an educational prototype, not a professional agricultural diagnosis tool.
- Prediction history and persistent user accounts are intentionally not included in this version. They can be added later without redesigning the current module structure.
