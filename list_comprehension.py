num=int(input("Enter a number:"))
odd_numbers=[]
even_numbers=[]
for i in range(num):
    if i%2==0:
        even_numbers.append(i)
    else:
        odd_numbers.append(i)
print("Odd numbers:",odd_numbers)
print("Even numbers:",even_numbers)
fruits = ["pineapple", "kiwi", "grapes", "banana", "dragonfruit"]
capital=[]
for fruit in fruits:
    if fruit:
        capital.append(fruit[0].upper() + fruit[1:])
    else:
        capital.append(fruit)
print("Original list:", fruits)
print("Updated list:", capital)