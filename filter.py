data=[23,22,36,54,59,90]

def even(num):
    if num%2==0:
        return True
    else:
        return False

fil_obj = list(filter(even,data))

for ele in fil_obj:
    print(ele)

print(fil_obj)

########################################################
num=[1,2,3,4,5,6,7]
fil=list(filter(lambda nums:nums>2,num))## using lamda function
print(fil)