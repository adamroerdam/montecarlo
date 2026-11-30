
import numpy as np
from collections.abc import Callable




def propagate(
        rng: np.random.Generator,
        inputs: list,
        f: Callable,
        n_samples: int
        ) -> np.ndarray:
    """
    Propagation using the Monte Carlo method

    Parameters:
        rng: random number generator
        inputs: lists of data in distributions with respective parameters
        f: function
        n_samples: number of samples
    Returns:
        result of f evaluated by samples

    """
    all_samples = []
    for distribution in inputs:
        if distribution[0] == "normal":
            samples = rng.normal(
                distribution[1], 
                distribution[2], 
                n_samples
            )


        elif distribution[0] == "poisson":
            samples = rng.poisson(
                distribution[1],  
                n_samples
            )

        
        elif distribution[0] == "constant":
            samples = np.full(
                n_samples,
                distribution[1], 
            )


        elif distribution[0] == "empirical":
            samples = rng.choice(
                distribution[1], 
                n_samples
            )

        all_samples.append(samples)


        elif distribution[0] == "uniform":
            samples = rng.uniform(
                distribution[1], distribution[2],
                n_samples
            )

        all_samples.append(samples)
    
    return f(*all_samples)