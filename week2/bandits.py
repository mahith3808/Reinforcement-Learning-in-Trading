import numpy as np


class Bandit:
    def __init__(self, mean=0, stddev=1):
        self.__mean = mean
        self.__stddev = stddev

    def pullLever(self):
        '''This method simulates pulling the lever of the bandit and returns the reward'''
        return np.random.normal(self.__mean, self.__stddev)