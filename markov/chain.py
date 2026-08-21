import numpy as np
import math
import scipy as sp
import pandas as pd
from scipy.linalg import eig

con_matrix_2018 = pd.read_csv()
con_matrix_2020 = pd.read_csv()
con_matrix_2022 = pd.read_csv()

class Markovchain:
    def __init__(self, transition_matrix):
        self.transition_matrix = transition_matrix
    def transition_probabilities():
