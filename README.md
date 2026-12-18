# CNN Handwritten Digit Prediction

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white) ![Keras](https://img.shields.io/badge/Keras-D00000?logo=keras) ![Deep Learning](https://img.shields.io/badge/Deep%20Learning-CNN-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

## Live Application

[Launch Streamlit Application](https://cnn-handwritten-digit-prediction-cacghrdvltftaqsvu6ofdq.streamlit.app/)

## Project Overview

An AI-powered computer vision application designed to recognize handwritten digits (0–9) using a Convolutional Neural Network (CNN). The project combines image preprocessing, deep learning, model evaluation and an interactive Streamlit interface for digit prediction and confidence scoring.

## Business Problem

Manually entering handwritten numerical information is time-consuming and prone to errors. Handwritten digit recognition can support automated data entry and document digitization.

## Key Features

- Handwritten digit classification (0–9)
- Image preprocessing and normalization
- CNN-based feature extraction
- Model evaluation and confusion matrix analysis
- Digit prediction with confidence scores
- Interactive Streamlit web interface
- Saved Keras model for inference

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| TensorFlow and Keras | Deep learning model development |
| CNN | Image feature extraction and classification |
| MNIST | Training and evaluation dataset |
| Jupyter Notebook | Experimentation and model training |
| Streamlit | Interactive web application |

## Dataset

The MNIST dataset contains 70,000 grayscale handwritten digit images, each measuring 28 × 28 pixels.

| Dataset | Images |
|---|---:|
| Training | 60,000 |
| Testing | 10,000 |
| Classes | 10 (digits 0–9) |

## Project Workflow

```mermaid
graph TD
    A[MNIST Dataset] --> B[Image Preprocessing]
    B --> C[CNN Model Training]
    C --> D[Model Evaluation]
    D --> E[Save Keras Model]
    E --> F[Streamlit Application]
    F --> G[Digit Prediction and Confidence]
```

## CNN Architecture Overview

| Layer | Responsibility |
|---|---|
| Input | Receives grayscale digit images |
| Convolution | Extracts visual features such as edges and shapes |
| ReLU | Introduces nonlinearity |
| Max Pooling | Reduces spatial dimensions |
| Flatten | Converts feature maps into a vector |
| Dense | Learns classification relationships |
| Softmax | Produces probabilities for the 10 digit classes |

## Model Evaluation

The model evaluation workflow includes classification accuracy and confusion matrix analysis to identify correctly classified and misclassified digits. Refer to the training notebook for experiment results.

## Project Structure

```text
CNN-Handwritten-Digit-Prediction/
├── CNN_Handwritten_Digit_Recognition.ipynb
├── app.py
├── mnist_cnn.keras
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/davidcraj309-dev/CNN-Handwritten-Digit-Prediction.git
cd CNN-Handwritten-Digit-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If the saved model is unavailable, run all cells in `CNN_Handwritten_Digit_Recognition.ipynb` to generate `mnist_cnn.keras`.

Launch the application:

```bash
streamlit run app.py
```

## Potential Real-World Applications

- Banking: handwritten cheque digit recognition
- Education: numerical answer digitization
- Logistics: postal code recognition
- Business: handwritten form digitization
- Document processing: numerical data extraction

These are potential use cases; production document recognition would require additional training and validation.

## Future Enhancements

- Multi-digit number recognition
- Improved recognition of real-world handwritten images
- OCR-based document processing
- FastAPI model serving
- Generative AI integration for intelligent document understanding

## Author

**David Raj — Aspiring Generative AI Engineer**

[GitHub Profile](https://github.com/davidcraj309-dev)
