# section a(i)
def rectangle_area(length , width):
  area = length * width
  return area
result = rectangle_area(6 , 3 )
print(f"the area of the rectangle is  {result}")   #output is the area of the rectangle is 18

# sectiona(ii)
integers  = int([3 , 8 , 5 ,10 , 11 , 14])
for num in integers:
    if(integers % 2 == 0 ):   #checking if the number is even 
       sum +=1
print(f"the sum of even numbers :", sum )   #output is 32

# sectiona(iii)
number1 = int(input("enter the first number :"))
number2 = int(input("enter the second number :"))
number3 = int(input("enter the third number :"))
sum = (number1 + number2 + number3)
largest = max(number1 , number2 , number3)
smallest = min(number1 , number2 , number3 )
print(f"the sum of the three numbers is : {sum }")   # output is 8
print(f"the largest number in the three is : {largest}") #output is 4
print(f"the smallest number in the three is : {smallest }")  #output is  1


# sectiona(iv)
student_record = {"name" :"Grace Nakato",
                  "score" :"80" ,"grade":"B"}
student_record["score"] = 95
student_record["school"] = "WITI"
print(student_record)

