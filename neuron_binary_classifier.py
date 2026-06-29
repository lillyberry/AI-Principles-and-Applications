"""
Demonstration of a single-neuron binary classifier using two activation functions.
"""

from math import exp


def sigmoid(x):
    """
    Compute the sigmoid activation for a scalar input.

    The sigmoid maps any real number into the interval (0, 1), which is useful
    for interpreting the neuron's output as a probability-like score.
    """
    return 1.0 / (1.0 + exp(-x))


def step_function(x):
    """
    Compute the Heaviside step activation for a scalar input.

    This returns 1 for non-negative values and 0 otherwise. It is a simple
    threshold-based activation that is often used in binary decision logic.
    """
    return 1.0 if x >= 0 else 0.0


def single_neuron(inputs, weights, bias=0.0, activation="sigmoid"):
    """
    Evaluate one neuron for a given input vector.

    Parameters:
        inputs: A list of numeric features.
        weights: A list of weights matching the length of inputs.
        bias: Optional bias term added before activation.
        activation: Either "sigmoid" or "step".

    Returns:
        The neuron's output after applying the selected activation function.
    """
    if len(inputs) != len(weights):
        raise ValueError("inputs and weights must have the same length")

    linear_output = bias
    for value, weight in zip(inputs, weights):
        linear_output += value * weight

    if activation == "sigmoid":
        return sigmoid(linear_output)
    if activation == "step":
        return step_function(linear_output)
    raise ValueError("activation must be either 'sigmoid' or 'step'")


def generate_synthetic_dataset(size=12):
    """
    Create a deterministic synthetic binary dataset.

    Each sample is a 2D point and the label is based on a simple linear rule.
    The dataset is designed to be easy to understand and linearly separable.
    """
    if size <= 0:
        raise ValueError("size must be positive")

    dataset = []
    for i in range(size):
        x1 = i / max(size - 1, 1)
        x2 = (i % 3) / 2.0
        features = [x1, x2]
        label = 1 if (x1 + 0.5 * x2 - 0.4 > 0) else 0
        dataset.append((features, label))
    return dataset


def calculate_weights(dataset, activation="sigmoid", learning_rate=0.1, epochs=200):
    """
    Estimate neuron weights from a labeled dataset.

    This uses a simple update rule that adjusts the weights toward reducing the
    prediction error. The chosen activation controls how the error is interpreted.
    """
    if not dataset:
        raise ValueError("dataset must not be empty")

    num_features = len(dataset[0][0])
    weights = [0.0] * num_features
    bias = 0.0

    for _ in range(epochs):
        for features, target in dataset:
            prediction = single_neuron(
                features,
                weights,
                bias=bias,
                activation=activation,
            )

            if activation == "sigmoid":
                error_signal = (target - prediction) * prediction * (1.0 - prediction)
            else:
                error_signal = target - prediction

            for i in range(num_features):
                weights[i] += learning_rate * error_signal * features[i]
            bias += learning_rate * error_signal

    return weights, bias


def binary_classifier(dataset, weights, activation="sigmoid", bias=0.0):
    """
    Apply the neuron to every sample in a dataset.

    The function returns a list of outputs for the given feature vectors.
    It is intended for use with a precomputed weight vector and a selected
    activation function.
    """
    return [
        single_neuron(sample, weights, bias=bias, activation=activation)
        for sample in dataset
    ]


if __name__ == "__main__":
    dataset = generate_synthetic_dataset(10)
    weights, bias = calculate_weights(dataset, activation="sigmoid")
    predictions = binary_classifier(
        [sample for sample, _ in dataset],
        weights,
        activation="sigmoid",
        bias=bias,
    )

    print("Synthetic dataset:")
    for features, label in dataset:
        print(f"  features={features}, label={label}")

    print("\nLearned weights and bias:")
    print(f"  weights={weights}")
    print(f"  bias={bias}")

    print("\nPredictions:")
    for features, prediction in zip([sample for sample, _ in dataset], predictions):
        print(f"  features={features}, prediction={prediction:.4f}")