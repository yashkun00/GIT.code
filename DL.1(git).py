import numpy as np
from tensorflow.keras import sequential
from tensorflow.keras.layer import Dense 

x = np.array([[1], [2], [3], [4]])
y = np.array([[3], [6], [9], [12]])

model =  sequential([Dense(1, input_shape=(1, ))])
model.compile(optimizer='sgd', loss='mean_squared_error')

model.fit(x,y, epochs=100, verbose=0)

print(model.predict(np.array([[8]])))
