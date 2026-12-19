import numpy as np
from typing import Any # import a type hint that allows any kind of variable type
from collections.abc import Callable

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ...


class Constant(RandomInput):
    """
    Represents a list of a constant value
    """

    def __init__(self, constant: float) -> None:
        self.constant = constant

    def sample(self, rng: np.random.Generator) -> float:
        """
        Samples a list of the given value.
        """
        return self.constant

class Empirical(RandomInput):
    """
    Represents an empirical distribution.
    """

    def __init__(self, values: list[float]) -> None:
        self.values = values

    def sample(self, rng: np.random.Generator) -> float:
        """
        Takes a random sample from the empirical distribution.
        """
        return rng.choice(self.values)



class Model(RandomInput): 
    """
    Represents a model where you can define your own function within its bounds.
    """
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator) -> Any:
        """
        Generate a value by estimating the given model.
        """
        return self.model(rng) #