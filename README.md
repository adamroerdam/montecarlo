# Monte carlo uncertainty propagation

## Why this exists
This package propagate uncertainties through a function using Monte Carlo sampling.
It allows users to define input variables with different probability
distributions. Several input types are already implemented
(Normal, Constant, Poisson, Uniform and Empirical).
Users can also define their own distributions using the Model class.


## Installation

Clone the GitHub repository:

```bash
git clone https://github.com/adamroerdam/montecarlo.git
```

Go to the folder:

```bash
cd montecarlo
```

Activate your environment:

```bash
conda activate <environment>
```

Install the package:

```bash
pip install -e .
```


## Main API
write a little overview of the main things the user would interact with from your package:



`RandomInput` is the base class for all input distributions.
It defines the common `sample(rng)` method used to generate
individual values.

You can provide any random distribution, either defining your own or taking one given in this package and input it into the function. 

### Available input types

- `Normal(mean, std)`: Normal distribution.
- `Uniform(low, high)`: Uniform distribution.
- `Poisson(lam)`: Poisson distribution.
- `Constant(constant)`: Constant value
- `Empirical(values)`: Randomly samples from given values.
- `Model(model)`: Samples using a user-defined function.

The main function of the package is:

```python
propagate(rng, inputs, f, n_samples)
```

The function samples one value from each input distribution
and evaluates the provided function for each simulation. It returns a numpy array containing the result of the montecarlo simulation.


## Minimal Example


```python
import numpy as np
from montecarlo import Normal, Constant, propagate

rng = np.random.default_rng(0)

def cannon_ball(v, theta, g):
    return v**2 * np.sin(2 * np.deg2rad(theta)) / g

inputs = [
    Normal(20, 1),
    Normal(30, 5),
    Constant(9.81)
]

results = propagate(rng, inputs, cannon_ball, 10000)

print("Mean range:", np.mean(results))
print("Standard deviation:", np.std(results))
```
