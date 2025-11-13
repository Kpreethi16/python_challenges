n= [1,2,3,4,5,6,8]
even_numbers=[]
for i in n:
    if i%2==0:
        even_numbers.append(i)
        even_numbers.sort(reverse=True)
print(even_numbers)

# num = int(input("enter a number: "))
# even_numbers=[]
# for i in range(1,num+1):
#     if i%2==0:
#         even_numbers.append(i)

# even_numbers.sort(reverse=True)
# print(even_numbers)



