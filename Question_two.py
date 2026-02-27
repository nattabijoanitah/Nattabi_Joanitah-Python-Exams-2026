# section b (i)
Student_Name = (input("Enter the students name :"))  #output is Mary Tendo
Student_Number = int(input("Enter the students_Number :")) #output is SEP24/BCS/042U/F
Mathematics = int(input("Enter the mathematics marks :"))  #output is 85
Database_Systems =int(input("Enter the marks for Databaase_systems")) #output is 78
Web_Development = int(input("Enter the Web_development marks :")) #output is 92
average_mark =int((Mathematics + Database_Systems + Web_Development) / 3)
print(f"the following are the student details")
print(f"the students avearage mark is {average_mark:.2f}") #output is 85.00 since we have converted to 2 decimal places .

# section b )(ii)
distanceTravelled = int(input ("Enter the distance travelled in kilometers :"))  #output is 9000
fuelUsed = int(input("Enter the amount of fuel in litres :"))     #output is 1000
FuelEfficiency = int(distanceTravelled / fuelUsed)
print(f"the cars fuel effieciency is {FuelEfficiency}")   #output is 9


# section b (iii)
for numbers in range (1 , 51):
  result = numbers % 3==0
  print(result)