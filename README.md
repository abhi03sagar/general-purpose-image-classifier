# General Purpose Image Classifier (CIFAR-10)

This project implements a Convolutional Neural Network (CNN) using TensorFlow and Keras to classify images into 10 distinct categories. It utilizes the famous CIFAR-10 dataset, which consists of 60,000 32x32 color images.

## 🎯 Project Overview

The script performs the following steps:
1.  **Data Loading**: Downloads and loads the CIFAR-10 dataset.
2.  **Preprocessing**: Normalizes pixel values to the range 0-1.
3.  **Visualization**: Displays a sample of the training images.
4.  **Model Building**: Constructs a CNN with 3 convolutional layers and 2 dense layers.
5.  **Training**: Trains the model for 10 epochs using the Adam optimizer.
6.  **Evaluation**: Calculates accuracy on unseen test data.
7.  **Saving**: Saves the trained model as `cifar10_classifier.keras`.

## 📂 Dataset Classes

The model is trained to recognize the following 10 classes:
*   Airplane
*   Automobile
*   Bird
*   Cat
*   Deer
*   Dog
*   Frog
*   Horse
*   Ship
*   Truck

## 🛠️ Prerequisites

*   Python 3.8+
*   TensorFlow
*   Matplotlib
*   NumPy

## 🚀 Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/YOUR_USERNAME/general-purpose-image-classifier.git
    cd general-purpose-image-classifier
    ```

2.  **Create a Virtual Environment (Optional but Recommended)**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Mac/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install tensorflow matplotlib numpy
    ```

## 🏃‍♂️ Usage

Run the main script to start the training process:

```bash
python main.py
```

**Note:** During execution, a window will pop up showing sample images. **You must close this window** for the training process to begin.

## 🧠 Model Architecture

The model uses a Sequential API with the following layers:
1.  **Conv2D** (32 filters) + **MaxPooling2D**
2.  **Conv2D** (64 filters) + **MaxPooling2D**
3.  **Conv2D** (64 filters)
4.  **Flatten**
5.  **Dense** (64 units, ReLU activation)
6.  **Dense** (10 units, Output layer)

## 📊 Results

After training for 10 epochs, the model typically achieves an accuracy between **70% - 75%** on the test set. A graph displaying// filepath: c:\Users\Abhinav Sagar\Documents\general-purporse-image-classifier\README.md
# General Purpose Image Classifier (CIFAR-10)

This project implements a Convolutional Neural Network (CNN) using TensorFlow and Keras to classify images into 10 distinct categories. It utilizes the famous CIFAR-10 dataset, which consists of 60,000 32x32 color images.

## 🎯 Project Overview

The script performs the following steps:
1.  **Data Loading**: Downloads and loads the CIFAR-10 dataset.
2.  **Preprocessing**: Normalizes pixel values to the range 0-1.
3.  **Visualization**: Displays a sample of the training images.
4.  **Model Building**: Constructs a CNN with 3 convolutional layers and 2 dense layers.
5.  **Training**: Trains the model for 10 epochs using the Adam optimizer.
6.  **Evaluation**: Calculates accuracy on unseen test data.
7.  **Saving**: Saves the trained model as `cifar10_classifier.keras`.

## 📂 Dataset Classes

The model is trained to recognize the following 10 classes:
*   Airplane
*   Automobile
*   Bird
*   Cat
*   Deer
*   Dog
*   Frog
*   Horse
*   Ship
*   Truck

## 🛠️ Prerequisites

*   Python 3.8+
*   TensorFlow
*   Matplotlib
*   NumPy

## 🚀 Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/YOUR_USERNAME/general-purpose-image-classifier.git
    cd general-purpose-image-classifier
    ```

2.  **Create a Virtual Environment (Optional but Recommended)**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Mac/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install tensorflow matplotlib numpy
    ```

## 🏃‍♂️ Usage

Run the main script to start the training process:

```bash
python main.py
```

**Note:**