# 🎓 Student Score Predictor using TensorFlow

## 📌 Project Overview

This project implements a simple Linear Regression model using **TensorFlow (Keras)** to predict a student's exam score based on the number of hours studied.

The model is trained on a small dataset and learns the relationship between study time and exam performance.

---

## 🧠 Problem Statement

Given the dataset:

| Hours Studied | Exam Score |
|---------------|------------|
| 1.0           | 52         |
| 2.0           | 55         |
| 3.0           | 58         |
| 4.0           | 61         |
| 5.0           | 64         |

Predict the score for a student who studies a new number of hours.

---

## 🏗️ Model Architecture

The model is built using TensorFlow's Sequential API:

```python
model = tf.keras.Sequential([
    tf.keras.Input(shape=(1,)),
    tf.keras.layers.Dense(1)
])

## Results 

Loss: 0.4204092025756836

Predicted marks for 10.0 hrs: 81.68067932128906
