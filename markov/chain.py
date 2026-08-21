import numpy
import math
import scipy
import pandas


class Markovchain:
    def __init__(self, transition_matrix):
        self.transition_matrix = transition_matrix
