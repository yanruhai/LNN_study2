from time import sleep

import numpy as np
from tqdm import tqdm

from lnn import Proposition, And, World


class MyTest:
    def __init__(self,count=10):
        self.cur=0
        self.count=count
        self.arr=np.arange(count)

    def __iter__(self):
        return self

    def __next__(self):
        if self.cur==self.count:
            raise StopIteration
        value=self.arr[self.cur]
        self.cur+=1
        return value


for i in MyTest(100):
    sleep(0.01)
    print(i)

A = Proposition("A")
B = Proposition("B")
AB = And(A, B, world=World.AXIOM)
neuron_cls = type(AB.neuron)