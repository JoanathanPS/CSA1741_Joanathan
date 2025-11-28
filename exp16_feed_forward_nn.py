import numpy as np

def sigmoid(x): return 1 / (1 + np.exp(-x))
def sigmoid_deriv(x): return x * (1 - x)

X = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([[0],[1],[1],[0]])

w1 = np.random.uniform(size=(2, 2))
b1 = np.random.uniform(size=(1, 2))
w2 = np.random.uniform(size=(2, 1))
b2 = np.random.uniform(size=(1, 1))

for _ in range(10000):
    # Forward
    h = sigmoid(np.dot(X, w1) + b1)
    out = sigmoid(np.dot(h, w2) + b2)
    
    # Backprop
    d_out = (y - out) * sigmoid_deriv(out)
    d_h = d_out.dot(w2.T) * sigmoid_deriv(h)
    
    w2 += h.T.dot(d_out) * 0.1
    b2 += np.sum(d_out, axis=0) * 0.1
    w1 += X.T.dot(d_h) * 0.1
    b1 += np.sum(d_h, axis=0) * 0.1

print("Output:", out)
