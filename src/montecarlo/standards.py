import numpy as np
from .kinds import RandomInput


class Normal(RandomInput):

    """
    Represents a normal distribution with a mean and std.
    """

    def __init__(self, mean: float, std: float) -> None:

        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        """
        Samples a random value from the distribution.
        """
        return rng.normal(self.mean, self.std)


class Uniform(RandomInput):
    """
    Represents a uniform distribution between lower and higher bound.
    """
    def __init__(self, low: float, high: float) -> None:
        # store min and max as attributes
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        """
        Samples a random value from the distribution.
        """
        return rng.uniform(self.low, self.high)


class Poisson(RandomInput):
    """
    Represents a poisson distribution with a mean.
    """
    def __init__(self, lam: float) -> None:
        self.lam = lam


    def sample(self, rng: np.random.Generator) -> int:
        """
        Samples a random value from the distribution.
        """
        return rng.poisson(self.lam)