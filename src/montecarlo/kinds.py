import numpy as np
from typing import Any # import a type hint that allows any kind of variable type
from collections.abc import Callable

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ...


class Constant(RandomInput):

    def __init__(self, constant: float) -> None:
        self.constant = constant

    def sample(self, rng: np.random.Generator) -> float:
        return self.constant

class Empirical(RandomInput):

    def __init__(self, values: list[float]) -> None:
        self.values = values

    def sample(self, rng: np.random.Generator) -> float:
        return rng.choice(self.values)



class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng) # when asking for a random number, return call the provided model function