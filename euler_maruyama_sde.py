import matplotlib.pyplot as plt
import numpy as np


def main():
    # SDE in the form dX(t) = lambda X(t)dt + mu X(t)dW(t)
    X0 = 1.0
    lamb = 2
    mu = 1
    f = lambda x: lamb*x
    g = lambda x: mu*x
    T = 1.0
    n = 100
    dt = T/n
    t = np.linspace(0, T, n+1)

    # Brownian motion with W(0) = 0
    dW = np.random.normal(0, np.sqrt(dt), n)
    W = np.concatenate(([0], np.cumsum(dW)))

    # Euler-Maruyama approximation
    X = np.empty(n+1)
    X[0] = X0
    for j in range(n):
        X[j+1] = (X[j] + f(X[j])*dt + g(X[j])*(W[j+1]-W[j]))

    # Compare with the exact solution of the SDE
    X_sol = X0 * np.exp((lamb - 0.5*mu**2)*t + mu*W)

    plt.figure(figsize=(8, 5))
    plt.plot(t, X, label="Euler-Maruyama")
    plt.plot(t, X_sol, label="Solution", linestyle="--")
    plt.xlabel("t")
    plt.ylabel("X(t)")
    plt.legend()
    plt.title("Euler-Maruyama Approximation vs Solution")
    plt.show()


if __name__ == "__main__":
    main()