import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

hrs = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
soe = np.array([52, 55, 58, 61, 64])

model = tf.keras.Sequential([
    tf.keras.Input(shape=(1,)),
    tf.keras.layers.Dense(1)
])

model.compile(
    optimizer = 'sgd',
    loss = 'MSE'
)

history = model.fit(hrs, soe, epochs = 1000, verbose = 0)

loss = history.history['loss'][-1]
print("the loss : ", loss)

n = float(input("enter the hours of study"))

predict = model.predict(np.array([n]))
print(f"the predicted marks for {n} hrs : {predict[0][0]}")

plt.scatter(hrs , soe, label = "actual data")

predict_line = model.predict(hrs)
plt.plot(hrs, predict_line, label = 'model prediction')

plt.legend()
plt.show()

