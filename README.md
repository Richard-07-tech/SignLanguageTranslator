# 🤟 Sign Language Translator

A computer vision project that recognizes hand signs using OpenCV, MediaPipe, and Machine Learning.

## 📌 Project Goal

The goal of this project is to translate hand signs into text by:

- Detecting a hand using a webcam
- Extracting 21 hand landmarks (63 features)
- Training a machine learning model
- Predicting hand signs in real time

---

## 🛠 Technologies Used

- Python 3.12
- OpenCV
- MediaPipe
- Pandas
- Scikit-learn
- Joblib

---

## 📁 Project Structure

```
SignLanguageTranslator/
│
├── hand_tracker.py
├── collect_data.py
├── train_model.py
├── dataset.csv
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ✅ Completed

- Webcam integration
- Hand detection using MediaPipe
- 21 landmark extraction
- Dataset collection for signs A–E
- GitHub project setup

---

## 🚧 Current Status

Dataset collection has been implemented.

A bug currently exists where the CSV file is storing only the labels instead of the landmark coordinates. This needs to be fixed before training the machine learning model.

---

## 🚀 Future Work

- Fix dataset collection
- Retrain dataset
- Train Random Forest classifier
- Real-time prediction
- Word formation
- Text-to-Speech

---

## 👨‍💻 Team

Project developed by:
- Richy