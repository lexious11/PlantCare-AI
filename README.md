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

- Architecture: ResNet18, 38 classes
- Training: ImageNet transfer learning on PlantVillage, then fine-tuning with PlantDoc field photos

| Test data | Before fine-tuning | After fine-tuning |
|---|---|---|
| PlantDoc test (236 field images, 27 classes) accuracy | 22.88% | 59.75% |
| PlantDoc test macro F1 | 21.35% | 58.44% |
| PlantVillage test, leakage removed (10,663 images) accuracy | 99.10% | 98.80% |
| PlantVillage test macro F1 | 98.75% | 98.47% |

Field accuracy is still too low for diagnosis. PlantDoc (CC BY 4.0): https://github.com/pratikkayal/PlantDoc-Dataset

## Plant selection

Optionally, for each photo, the user can name the plant. The answer is then limited to that plant, using the original model probabilities. This relies on user input and does not change the reported accuracy.

## Leaf check

Before diagnosis, a frozen ImageNet ResNet18 with a logistic regression decides whether the photo is a leaf (`models/leaf_gate.pth`, trained in `notebooks/Penjaga_Pintu_Daun.ipynb`; non-leaf examples from Caltech-101). It does not detect leaves of unsupported plants.

## Disease information

Short summaries in `utils/disease_info.py` with a source link per disease, shown only when the model is confident. No pesticide doses or brands.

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
    └── resnet18_finetune_best.pth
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

## Model checkpoint

Put `resnet18_finetune_best.pth` (about 45 MB) in `models/`.

## Notes and limitations

- `app.py` coordinates the application. UI styling and page components are in `components/ui.py`.
- Model loading is handled in `utils/model.py`; image decoding and classification are in `utils/prediction.py`.
- Class order is checked against the checkpoint metadata when available.
- The application is an educational prototype, not a professional agricultural diagnosis tool.
- Prediction history and persistent user accounts are intentionally not included in this version. They can be added later without redesigning the current module structure.
