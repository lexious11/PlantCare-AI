

# PlantCare AI — K15 Plant Disease Classification

An academic Streamlit prototype that detects plant diseases from leaf photos. It covers 38 health and disease categories across 14 plants.

## Live Demo

Try PlantCare AI directly through Streamlit:

**[Open PlantCare AI](https://plantcare-ai-k15.streamlit.app/)**

No local installation is required.

## Features

- Upload up to 10 JPG or PNG images, or take a photo with the camera.
- Leaf check that rejects photos that do not look like a leaf.
- Optional plant selection per photo to narrow the answer.
- Confidence score, "not sure" warning below 70%, and top predictions.
- Grad-CAM heatmap showing which areas influenced the prediction.
- Symptoms, cause, treatment and prevention with source links for 26 disease classes.
- Runs on CPU.

## Model and results

ResNet18, pretrained on ImageNet, trained on PlantVillage with augmentation, then fine-tuned with PlantDoc field photos. The final checkpoint was selected on PlantDoc validation data.

PlantVillage experiments (original test set, 10,709 images):

| Model | Accuracy | Macro F1 |
|---|---|---|
| Baseline CNN | 97.64% | 96.75% |
| ResNet18 | 98.64% | 97.96% |
| ResNet18 + augmentation | 99.08% | 98.77% |

Effect of field fine-tuning:

| Test data | Before | After |
|---|---|---|
| PlantDoc test (236 images, 27 classes) accuracy | 22.88% | 59.75% |
| PlantDoc test macro F1 | 21.35% | 58.44% |
| PlantVillage test, leaked images removed (10,663) accuracy | 99.10% | 98.80% |
| PlantVillage test macro F1 | 98.75% | 98.47% |

We found 46 PlantVillage test images whose leaf also appeared in training (a trailing-space bug in leaf IDs) and removed them from the second table.

Leaf check (frozen ImageNet ResNet18 + logistic regression):

| Test data | Correct |
|---|---|
| Field leaf photos accepted | 98.3% |
| Objects from trained Caltech-101 categories rejected | 99.6% |
| Objects from unseen Caltech-101 categories rejected | 99.5% |

## Project structure

```text
├── app.py                 application flow
├── class_names.json
├── requirements.txt
├── components/ui.py       styling and page sections
├── utils/
│   ├── constants.py
│   ├── model.py           checkpoint loading
│   ├── prediction.py      image decoding and classification
│   ├── leaf_gate.py       leaf / not-leaf check
│   ├── gradcam.py         heatmap
│   └── disease_info.py    disease summaries and sources
├── notebooks/             training, field test, fine-tuning, error analysis, leaf check
└── models/
    ├── resnet18_finetune_best.pth
    └── leaf_gate.pth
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

Then open the local URL shown in the terminal, usually `http://localhost:8501`.

## Datasets

- [PlantVillage](https://github.com/spMohanty/PlantVillage-Dataset): training and lab testing.
- [PlantDoc](https://github.com/pratikkayal/PlantDoc-Dataset) (Singh et al., 2020, CC BY 4.0): field testing and fine-tuning.
- Caltech-101 (Li et al.): non-leaf examples for the leaf check.

## Limitations

- About 60% accuracy on field photos; not a professional diagnosis tool.
- The field test set is small (4 to 12 images per class) and may contain label errors.
- Only the listed plants and diseases are known. Leaves of other plants are not detected automatically.
- Blueberry, Orange, Raspberry, Soybean and Squash have only one category each.
- Disease summaries come mostly from sources outside Indonesia.

