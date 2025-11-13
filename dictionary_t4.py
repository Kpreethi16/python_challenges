my_list=['apple', 'banana', 'orange', 'pear','custard_apple']
vowels= "aeiou"
my_dict={}

for fruits in my_list:
    count=0
    for i in fruits:
        if i in vowels:
            count+=1
    my_dict[fruits]=count
print(my_dict)



