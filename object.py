import numpy as np

np.random.seed(0)

X = [[0.2, 0.8, -0.5],
    [0.5, -0.91, 0.26],
    [-0.26, -0.27, 0.17]]


class Layer_Dense:
    def __init__(self, n_inputs, n_neurons):
        self.weights = 0.10* np.random.randn(n_inputs, n_neurons)
        self.biases = np.zeros((1, n_neurons))
    def forward(self, inputs):
        self.output = np.dot(inputs, self.weights) + self.biases


layer1 = Layer_Dense(3, 5)
layer1.forward(X)
layer2 = Layer_Dense(5, 4)
layer2.forward(layer1.output)
print(layer1.output)
print(layer2.output)

