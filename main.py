def solveQuadratic (a,b,c):
  if a == 0 and not b==0: # Linear equation bx+c=0
     x = -c/b
     print(f"There is one root and it is {x}")

  elif a == 0 and b==0:
        print("There is no x to solve for! No roots!")

  elif not a == 0 and b**2-4*a*с == 0:
     x = (-b) / (2*a)
     print(f"There is one root and it is {x}")

  elif not a == 0 and b**2 - 4*a*c < 0:
     print("There are no real roots!")

  elif not a == 0 and b**2 - 4*a*c > 0:
      delta = b**2 - 4*a*c
      x1 = x = (-b + delta**0.5)/ (2*a)
      x2 = x = (-b - delta**0.5)/ (2*a)
      print(f"There are two roots and they are {x1} and {x2}")

  else:
          print("Oh something went wrong")

print("Welcome to the quadratic solver:")

a= float(input("a: "))
b= float(input("b: "))
c= float(input("c: "))
