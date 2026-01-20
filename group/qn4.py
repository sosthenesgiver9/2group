#for integer
def change_number(x):
    x=100

num=5
print(f"integer before call the change_number function:{num}")
change_number(num)
print(f"integer after call the change_number function:{num}")
#for list
def change_list(lst):
    lst[0]=999

my_list=[1,2,3]
print(f"list before call:{my_list}")
change_list(my_list)
print(f"list after call:{my_list}")
#THE DIFFERENCE:
#In integer no change because it is pass by value like behavior
#In list there is a change because it is a pass-by reference like behavior

#CONCLUSION:Python uses mechanism called pass by object reference if the object is
 #immutable exampleinteger,string or tuple it behaves call by value
 #if object is mutable like list or dictionary it behaves like call by reference





