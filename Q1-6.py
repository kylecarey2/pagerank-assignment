import numpy as np

# Matrices
H = np.array([[0, 1/3, 1/2],
              [1, 1/3, 1/2],
              [0, 1/3, 0]])

S = np.ones((3, 3)) * (1/3) # Matrix of all 1/3

alpha = 0.15

# Calculate Google Matrix G
G = (1 - alpha) * H + alpha * S

print("Google Matrix G:")
print(G)
print()

# Find stationary vector of G
vals, vecs = np.linalg.eig(G)
idx = np.argmin(np.abs(vals - 1))
v = vecs[:, idx].real
pagerank = v / v.sum()

print("PageRank Vector:")
print(pagerank)