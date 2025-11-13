import numpy as np
import pandas as pd

mat= np.arange(1,26).reshape(5,5)
diagonal_elements= np.diagonal(mat)
print(sum(diagonal_elements))

