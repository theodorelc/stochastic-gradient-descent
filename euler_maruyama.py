import matplotlib.pyplot as plt
import numpy as np


def main():
    # SDE in the form X(t) = X_0 + int f(X_s) ds + int g(X_s) dW_s
    X0 = 1.0
    f = lambda x: -x
    g = lambda x: 0.5
    T = 1.0
    n = 1000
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

    # Compare with ODE dx/dt=-x, which has solution x(t)=x0*exp(-t)
    X_ode = X0 * np.exp(-t)

    plt.figure(figsize=(8, 5))
    plt.plot(t, X, label="Euler-Maruyama")
    plt.plot(t, X_ode, label="ODE solution", linestyle="--")
    plt.xlabel("t")
    plt.ylabel("X(t)")
    plt.legend()
    plt.title("Euler-Maruyama Approximation vs ODE")
    plt.show()


if __name__ == "__main__":
    main()