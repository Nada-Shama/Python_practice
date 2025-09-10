#----------------1
def countDown(n):
    list=[]
    for number in range(n,-1,-1):
         list.append(number)
    return list
print(countDown(5))



#---------------2
def print_and_return(list):
    print(list[0])
    return list[1]

print(print_and_return([1, 2]))



#---------------3
def first_plus_length(list): 
    result = list[0]+len(list)
    return result

print(first_plus_length([1,2,3,4,5]))


#-----------------4
def values_greater_than_second(list):
    if(len(list)<2):
        return False 
    n_list=[]
    for n in list:
    	if list[n] > list[1]:
          n_list.append(list[n])

    print(len(n_list))
    return n_list

print(values_greater_than_second([5,2,3,2,1,4]))


#---------------5
def length_and_value(size,value) :
    list =[]
    for num in range(0,size,1):
        list.append(value)
    return list
    
print(length_and_value(4,7) )