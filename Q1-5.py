import numpy as np

# Define Markov matrix
H = np.array([[0, 1/3, 1/2],
              [1, 1/3, 1/2],
              [0, 1/3, 0]])

# Get eigenvalues and eigenvectors
vals, vecs = np.linalg.eig(H)

# index where the eigenvalue is 1
idx = np.argmin(np.abs(vals - 1))

# Extract the eigenvector and take the real part
v = vecs[:, idx].real

# Normalize
stationary_vector = v / v.sum()

print("Stationary Vector:")
print(stationary_vector)