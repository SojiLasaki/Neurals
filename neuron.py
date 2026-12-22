inputs = [1,2,3]
weights = [[0.2, 0.8, -0.5],
           [0.5, -0.91, 0.26],
           [-0.26, -0.27, 0.17]]
biases = [2, 3, 0.5]



# create black list
layers_output = []

# looop through each weight and bias for each neuron
for neuron_weights, neuron_bias in zip(weights, biases):
    
    neuron_output = 0

    # loop through each input and weight for the neuron
    for n_input, weight in zip(inputs, neuron_weights):
        neuron_output += n_input * weight
    neuron_output += neuron_bias