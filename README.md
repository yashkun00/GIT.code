# 🧠 Simple Neural Network Regression with TensorFlow

A beginner-friendly Deep Learning project that uses **NumPy** and **TensorFlow/Keras** to train a simple neural network for predicting numerical values.

The model learns a relationship between input values and their corresponding outputs, then uses that relationship to make a prediction for a new input.

---

## 📌 Project Overview

This project demonstrates the basic workflow of a neural network for a **regression problem**.

The model is trained using a small dataset:

```text
Input (X) → Output (Y)

1 → 2
2 → 6
3 → 9
4 → 12
```

After training, the model receives a new input value (`8`) and predicts its corresponding output.

---

## 🧠 How It Works

```text
NumPy Dataset
      ↓
Input & Output Data
      ↓
Build Dense Neural Network
      ↓
Compile Model
      ↓
Train Model
      ↓
Give New Input
      ↓
Generate Prediction
```

---

## 🛠️ Technologies Used

* Python
* NumPy
* TensorFlow
* Keras

---

## 📦 Installation

Install the required libraries:

```bash
pip install numpy tensorflow
```

---

## 📊 Dataset

The training data is created using NumPy:

```python
x = np.array([[1], [2], [3], [4]])
y = np.array([[2], [6], [9], [12]])
```

Here:

* `x` contains the input values.
* `y` contains the expected output values.

The neural network learns the relationship between these values during training.

---

## 🏗️ Model Architecture

The project uses a simple **Sequential neural network** containing one Dense layer:

```python
model = Sequential([
    Dense(1, input_shape=(1,))
])
```

The model has:

* 1 input feature
* 1 Dense layer
* 1 output neuron

This simple architecture makes it useful for understanding the fundamentals of neural network regression.

---

## ⚙️ Model Compilation

The model is compiled using:

```python
model.compile(
    optimizer='sgd',
    loss='mean_squared_error'
)
```

### Optimizer

**SGD (Stochastic Gradient Descent)** is used to update the model's weights during training.

### Loss Function

**Mean Squared Error (MSE)** measures the difference between the predicted values and the actual values.

---

## 🚀 Training

The model is trained for 10 epochs:

```python
model.fit(
    x,
    y,
    epochs=10,
    verbose=0
)
```

During training, the model adjusts its weights to reduce the prediction error.

---

## 🔮 Prediction

After training, the model is given a new input:

```python
print(model.predict(np.array([[8]])))
```

The model uses the patterns learned from the training data to estimate the output for `8`.

Because this is a very small dataset and the model is trained for only a few epochs, the prediction may not exactly match a manually expected value.

---

## 📁 Project Structure

```text
📦 Simple-Neural-Network
│
├── main.py
├── README.md
└── requirements.txt
```

---

## 🎯 Learning Outcomes

This project helps demonstrate:

* NumPy arrays
* TensorFlow/Keras basics
* Sequential models
* Dense layers
* Neural network regression
* Model compilation
* SGD optimization
* MSE loss
* Model training
* Making predictions

---

## 🚀 Future Improvements

* Increase the training dataset.
* Train for more epochs.
* Experiment with different optimizers.
* Add additional Dense layers.
* Visualize the training loss.
* Compare predicted and actual values.
* Experiment with different learning rates.

---

## 👨‍💻 Author

**Yash**

⭐ If you found this project useful, consider giving the repository a star.
