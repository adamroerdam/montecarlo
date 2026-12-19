
import numpy as np
from collections.abc import Callable
from .kinds import RandomInput




def propagate(
        rng: np.random.Generator,
        inputs: list,
        f: Callable,
        n_samples: int
        ) -> np.ndarray:
    """

    """
    results = []
    for i in range(n_samples):
        samples = []
        for distribution in inputs:
            
            sample = distribution.sample(rng)
        
            samples.append(sample)
        result = f(*all_samples)
        results.append(result)
    return np.array(results)


