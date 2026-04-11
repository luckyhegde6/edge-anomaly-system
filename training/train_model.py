
import tensorflow as tf
import numpy as np

# synthetic data
X = np.random.rand(100,5)
y = (X.mean(axis=1) > 0.7).astype(int)

model = tf.keras.Sequential([
    tf.keras.layers.Dense(16, activation='relu', input_shape=(5,)),
    tf.keras.layers.Dense(8, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy')
model.fit(X, y, epochs=10)

model.save("model.h5")
