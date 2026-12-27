import inspect
from lnn import And

for cls in And.__mro__:
    if "__init__" in cls.__dict__:
        print("===", cls.__name__, "===")
        print(inspect.getsource(cls.__init__))