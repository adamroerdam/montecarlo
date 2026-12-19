import numpy as np
from .kinds import RandomInput


class Normal(RandomInput):
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)


class Uniform(RandomInput):
    def __init__(self, low: float, high: float) -> None:
        # store min and max as attributes
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided lkw and high by calling the `sample` method
        return rng.uniform(self.low, self.high)


class Poisson(RandomInput):
    def __init__(self, lam: float) -> None:
        # store mean and std as attributes
        self.lam = lam


    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean by calling the `sample` method
        return rng.poisson(self.lam)