# 🦷 OralScanAI

**AI-powered oral cancer screening using Convolutional Neural Networks**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-black?logo=flask)](https://flask.palletsprojects.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?logo=tensorflow)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](#-license)
[![Status](https://img.shields.io/badge/Status-Research%20%2F%20Educational-yellow)](#%EF%B8%8F-disclaimer)

OralScanAI is a web application that uses a custom CNN to classify oral cavity images as **Normal** or **Potentially Cancerous**, with a confidence score displayed alongside each prediction. It's built as a research/educational tool to explore how deep learning can support (never replace) early screening workflows.

> ⚠️ **This is not a diagnostic tool.** See the [Disclaimer](#%EF%B8%8F-disclaimer) before using it for anything beyond learning and experimentation.

---

## 📖 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Technologies Used](#%EF%B8%8F-technologies-used)
- [CNN Architecture](#-cnn-architecture)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [How It Works](#%EF%B8%8F-how-it-works)
- [Model Performance](#-model-performance)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [Disclaimer](#%EF%B8%8F-disclaimer)
- [Author](#-author)
- [Acknowledgements](#-acknowledgements)

---

## ✨ Features

| Feature | Description |
|---|---|
| 📤 Image upload | Drag-and-drop or browse to upload an oral cavity image |
| 🧠 CNN inference | Binary classification via a custom-trained Keras model |
| ✅ / ⚠️ Predictions | Labels output as **Normal** or **Potentially Cancerous** |
| 📊 Confidence score | Displays the model's prediction probability |
| 💻 Clean UI | Lightweight, responsive interface with no page reloads needed |
| ⚡ Fast local inference | Runs entirely on your machine — no external API calls |

---

## 🎬 Demo

> Add a screenshot or GIF of the app here once available:
> ```markdown
> ![App Screenshot](static/assets/demo.png)
> ```

---

## 🛠️ Technologies Used

| Category | Stack |
|---|---|
| Backend | Python, Flask |
| Deep Learning | TensorFlow, Keras |
| Image Processing | OpenCV, NumPy |
| Frontend | HTML, CSS |
| Model Format | `.keras` |

---

## 🧠 CNN Architecture

A sequential CNN designed for binary image classification:

```
Input (224 × 224 × 3)
   │
Conv2D (32 filters, 3×3) → ReLU
   │
MaxPooling2D (2×2)
   │
Conv2D (64 filters, 3×3) → ReLU
   │
MaxPooling2D (2×2)
   │
Conv2D (128 filters, 3×3) → ReLU
   │
MaxPooling2D (2×2)
   │
Flatten
   │
Dense (128 neurons) → ReLU
   │
Dropout (regularization)
   │
Dense (1 neuron) → Sigmoid (Binary Classification)
```

**Loss:** Binary Crossentropy · **Optimizer:** Adam · **Metric:** Accuracy

---

## 📂 Project Structure

```
OralScanAI/
│
├── app.py                     # Flask application entry point
├── oral_cancer_model.keras    # Trained CNN model
├── requirements.txt           # Python dependencies
├── runtime.txt                # Runtime version (for deployment)
│
├── static/
│   ├── css/                   # Stylesheets
│   └── uploads/                # User-uploaded images
│
├── templates/
│   └── index.html             # Main web interface
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- pip

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/OralScanAI.git
cd OralScanAI
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Flask application
```bash
python app.py
```

### 5. Open in your browser
```
http://127.0.0.1:5000
```

---

## 🖥️ How It Works

```
Upload Image → Flask Backend → Preprocessing → CNN Model → Prediction → Result Displayed
```

1. **Upload** — User submits an oral cavity image via the web interface.
2. **Receive** — Flask accepts and temporarily stores the image.
3. **Preprocess** — The image is resized to **224 × 224 pixels** and pixel values are normalized to `[0, 1]`.
4. **Predict** — The CNN model runs inference on the preprocessed image.
5. **Classify** — Output is thresholded into **Normal** or **Potentially Cancerous**.
6. **Display** — The predicted class and confidence score are rendered back to the user.

---

## 📊 Model Performance

> Fill in with your actual evaluation metrics once benchmarking is complete:

| Metric | Score |
|---|---|
| Accuracy | `--` |
| Precision | `--` |
| Recall | `--` |
| F1-Score | `--` |
| AUC-ROC | `--` |

**Dataset:** Sourced from Kaggle · **Train/Val/Test split:** `--`

---

## 📈 Roadmap

- [ ] Grad-CAM visualization for explainable AI (highlight regions influencing predictions)
- [ ] Multi-class oral disease classification (beyond binary)
- [ ] Improved accuracy with a larger, more diverse dataset
- [ ] Mobile application support
- [ ] Cloud storage and database integration for scan history
- [ ] REST API endpoint for programmatic access
- [ ] Docker support for one-command deployment

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## ⚠️ Disclaimer

This project is intended **strictly for educational and research purposes**. It is:

- ❌ **Not** a certified medical device
- ❌ **Not** validated for clinical use
- ❌ **Not** a substitute for professional medical diagnosis

Predictions generated by this model **must not** be used for real-world diagnostic or treatment decisions. Always consult a qualified healthcare professional for any oral health concerns.

---

## 👩‍💻 Author

**Aishwarya M**
B.Tech Computer Science Engineering (IoT)
Presidency University, Bengaluru

---

## ⭐ Acknowledgements

- [TensorFlow](https://www.tensorflow.org/)
- [Keras](https://keras.io/)
- [Flask](https://flask.palletsprojects.com/)
- [Kaggle](https://www.kaggle.com/) — Dataset source
- [OpenCV](https://opencv.org/)

---

<p align="center">
  Made with 🧠 and ☕ for research and education.
</p>
