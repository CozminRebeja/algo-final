# Task 2 Report Draft: GA for ANN Training

## Goal
Train a 3-layer MLP/ANN using a Genetic Algorithm (GA) to classify the Breast Cancer Wisconsin dataset.

## Dataset
- Breast Cancer Wisconsin (Diagnostic)
- Features: 30
- Instances: 569
- Split: 80% train / 20% test (stratified)
- Standardized features using `StandardScaler`

## MLP Architecture
- Input: 30 features
- Hidden: 12 neurons
- Output: 1 neuron (sigmoid for binary classification)

## GA Configuration
- Population: 40
- Generations: 60
- Elite: 4
- Tournament size: 4
- Crossover rate: 0.8 (single-point)
- Mutation rate: 0.02 (Gaussian noise, scale 0.2)
- Initialization: uniform in [-1, 1]

## Results (Latest Run)
- Train Accuracy: 0.9868
- Test Accuracy: 0.9737
- Generations: 60

## Observations
- GA training achieved high test accuracy without backpropagation.
- Train and test accuracy are close, indicating limited overfitting under this configuration.

## Limitations
- Single hyperparameter configuration; results may vary with different population sizes or mutation rates.
- GA does not guarantee convergence to a global optimum; results depend on random seed.

## Conclusion
A GA-trained MLP reached strong classification performance on the Breast Cancer dataset, demonstrating that evolutionary optimization can effectively train a simple ANN. Future runs can explore larger populations and different mutation scales to test robustness.
