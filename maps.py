#map_obj=map(fun_name,iterable)

#The built-in map() function in Python applies a specified function to each item of an iterable (such as a list, tuple, or dictionary) and returns a lazy generator-like map object

names=['zidan','raj','upi']
def find(sim):
    return sim,len(sim)
mapped=map(find,names)
for ele in mapped:
    print(ele[0],"->>>",ele[1])