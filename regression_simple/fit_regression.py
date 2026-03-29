import numpy as np

def fit_linear_regression(X, y):
    x_mean = np.mean(X)
    y_mean = np.mean(y)
    
    num = np.sum((X - x_mean) * (y - y_mean))
    den = np.sum((X - x_mean)**2)
    
    beta_1 = num / den
    beta_0 = y_mean - (beta_1 * x_mean)
    
    return beta_0, beta_1

def predict(X, beta_0, beta_1):
    return beta_0 + beta_1 * X