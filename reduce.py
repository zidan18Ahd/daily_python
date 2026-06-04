#higher order 
import functools
nums=[1,2,3,4,5,6]
def func(a,b):
    return a+b

print(functools.reduce(func,nums))
