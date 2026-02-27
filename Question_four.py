# section c (i)
# Object-Oriented Programming (OOP) is a programming concept  that uses objects which are instances of classes—to represent data and methods that operate on that same data. 
# OOP is important in softaware developmnt because it is reusable.
# inheritance in OOP is  creating a new class based on the existing one

# section c (ii)
number = input("enter a string :")  # the user has to a string of witi college
def count_vowels(text):
    vowels = "aeiouAEIOU"  # include uppercase vowels
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
sentence = "witi college"
print(f"the total_vowel_count is :", count_vowels(sentence))


# section c(iii)
# defining a fuction and its parameters  as x and y
def operators (x , y ): 
  product= x * y
  return product 
print(f"the product of the two numbers is :{operators(6 , 7 )}")    #output is 42 


# section c (iv )
class Laptop:
  def __init__(self,brand , model , price ):
    self.brand = brand 
    self.model = model 
    self.price = price 
brand = "lenovo"
model = "core i7"
price = "UGX 1,200,000"
 
print(brand)
print(model)
print(price)

# section c (v)




