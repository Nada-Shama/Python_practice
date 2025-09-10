#---------------------------1
x = [ [5,2,3], [10,8,9] ] 
students = [
     {'first_name':  'Michael', 'last_name' : 'Jordan'},
     {'first_name' : 'John', 'last_name' : 'Rosales'}
]
sports_directory = {
    'basketball' : ['Kobe', 'Jordan', 'James', 'Curry'],
    'soccer' : ['Messi', 'Ronaldo', 'Rooney']
}
z = [ {'x': 10, 'y': 20} ]

x[1][0]= 15
students[0]['last_name']='Bryant'
sports_directory['soccer'][0]='Andres'
z[0]['y']=30

print(x,students,sports_directory,z)

#-----------------------------------3
def iterateDictionary(list):
   
       # print(f"First_name:{user['first_name']},  Last_name: {user['last_name']}  ")
        #print(', '.join([f"{key} -  {value}"  for key, value in user.items()]))
       
    for user in list:
        output = []
        for key, value in user.items():
                output.append(f"{key} - {value}")
        print(", ".join(output)) 

students = [
         {'first_name':  'Michael', 'last_name' : 'Jordan'},
         {'first_name' : 'John', 'last_name' : 'Rosales'},
         {'first_name' : 'Mark', 'last_name' : 'Guillen'},
         {'first_name' : 'KB', 'last_name' : 'Tonel'}
    ]
print(iterateDictionary(students))

#---------------------5
def iterateDictionary2(key_name, some_list):
    for dict in some_list:
        for key,value in dict.items():
            if key == key_name:
                print(value)

iterateDictionary2("last_name",students)

#--------------------------7
def printInfo(some_dict):
    for key, values in some_dict.items():
        print(f"{len(values)} {key}")
        for item in values:
            print(item)

        
dojo = {
    'locations': ['San Jose', 'Seattle', 'Dallas', 'Chicago', 'Tulsa', 'DC', 'Burbank'],
    'instructors': ['Michael', 'Amy', 'Eduardo', 'Josh', 'Graham', 'Patrick', 'Minh', 'Devon']
}

printInfo(dojo)