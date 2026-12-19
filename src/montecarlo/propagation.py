
import numpy as np
from collections.abc import Callable



def propagate(
        rng: np.random.Generator,
        inputs: list,
        f: Callable,
        n_samples: int
        ) -> np.ndarray:
    """
    Propagate uncertainties through a function using Monte Carlo sampling.

    Parameters:
        rng: NumPy random number generator.
        inputs: List of RandomInput objects representing the input variables.
        f: Function to evaluate using the sampled input values.
        n_samples: Number of Monte Carlo simulations.

    Returns:
        A NumPy array containing the result of each simulation.
    """
    results = []
    for _ in range(n_samples):
        samples = []
        for distribution in inputs:
            
            sample = distribution.sample(rng)
        
            samples.append(sample)
        result = f(*samples)
        results.append(result)
    return np.array(results)


