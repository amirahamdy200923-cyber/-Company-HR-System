print (" welcom to company system  ")
while True:
  print (""" 1. Calculating employee salary enter 1 
    2. Calculating employee bonus enter 2  
    3. To exit the program enter 3    
  """)
  CH =  input("Enter your choice: ")
  if CH == "1":
     name = input ("Enter employee name: ")
     salary = float(input("Enter employee salary: "))
     absence =  int(input("Enter employee absence: "))
     total =  salary  - (absence * 100)   
     print(f"Employee {name} salary is {total}")
  elif CH == "2":
    import random 
    bonus = random . randint  (100,1000)
    print(f"bonus is {bonus}")
  elif CH == "3":
    print("Exiting the program.")
    break
  else:
   print("Invalid choice. Please enter 1, 2, or 3.")
