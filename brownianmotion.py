import matplotlib.pyplot as plt
import numpy as np


def main():
    T = 1 # Total time
    n = 1000 # Number of steps
    dt = T/n # Time step
    num_paths = 20 # Number of paths

    paths = []
    for _ in range(num_paths):
        dW = np.random.normal(0, np.sqrt(dt), n) # List of increments
        W = np.cumsum(dW) # List of positions
        paths.append(W)

    paths_arr = np.array(paths)
    t = np.linspace(0, T, n)
    plt.figure(figsize=(8, 5))
    plt.plot(t, paths_arr.T)
    plt.xlabel("Time")
    plt.ylabel("Position")
    plt.title("Brownian Motion")
    plt.show()


if __name__ == "__main__":
    main()