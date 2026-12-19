# Header

## Why this exists
This package propagate uncertainties through a function using Monte Carlo sampling.
It allows you to use a desired distribution with your function. A few distributions are already defined (normal, constant, poisson, uniform, empirical) aswell as defining your own.


## Installation

Clone the GitHub repository:

```bash
git clone <https://github.com/adamroerdam/montecarlo.git> 
```

Go to the folder:

```bash
cd MandatoryProject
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

The main function of the package is:

```python
propagate(rng, inputs, f, n_samples)
```

The function samples one value from each input distribution
and evaluates the provided function for each simulation.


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
