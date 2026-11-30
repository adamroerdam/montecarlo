
import numpy as np

rng = np.random.default_rng(42)
n_samples = 10000
observed_data = [1, 3.2, 2.1, 5.2, 3.8, 4]

inputs = [
    ("normal", 0.0, 1.0), # X is Normal with mean 0 and sigma 1
    ("poisson", 1.0), # Y is Poisson with mean 1
    ("constant", 1),
    ("empirical", observed_data)
]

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

print(all_samples)

 
def f(w,x,y,z):
    return x*np.exp(-y)+w*z

result = f(*all_samples)

print(result)