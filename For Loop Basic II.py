#---------------------1
def biggie_size(list) :
    for n in range(len(list)):
        if list[n]>0:
            list[n]="big"
    return list

print(biggie_size([-1, 3, 5, -5]))



#------------------------2
def count_positives(list):
    count=0
    for n in range(len(list)):
        if list[n]>0:
            count+=1
    list[-1]=count
    return list

print(count_positives([-1,1,1,1]))


#---------------------3
def sum_total(list):
    sum=0
    for n in range(len(list)):
        sum+=list[n]
    return sum
print(sum_total([1,2,3,4]))


#---------------4
def average(list):
    x=sum_total(list)
    avr = x/len(list)
    return avr

print(average([1,2,3,4]))


#-------------------5
def length(list):
    count=0
    for n in range(len(list)):
        count+=1
    return count
print(length([1,2,3,4]))



#-----------------6
def minimum(list):
    if len(list) == 0:
        return False
    num= list[0]
    for n in range(len(list)):
        if list[n]<num:
            num = list[n]
    return num
            

print(minimum([37,2,1,-9]) )


#-------------------7
def maximum(list) :
    if len(list) == 0:
        return False
    num= list[0]
    for n in range(len(list)):
        if list[n]>num:
            num = list[n]
    return num

print(maximum([37,2,1,-9]))


#-----------------8
def ultimate_analysis(list):
   dict={}
   dict['sumTotal']=sum_total(list)
   dict['average']=average(list)
   dict['minimum'] =minimum(list)
   dict['maximum']=maximum(list)
   dict['length']=length(list)
   return dict
    
print(ultimate_analysis([37,2,1,-9]))


#------------------9
def reverse_list(list) :
    
    n = len(list)
    for i in range(n):
        list.insert(i, list.pop())  
    return list
print(reverse_list([37,2,1,-9]))