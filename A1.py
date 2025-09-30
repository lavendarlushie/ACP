def square(n): 
    return n*n

def cube(n): 
    return n*n*n

print("Choose one option : ")
print("\n 1.Square\n 2.Cube")
num = int(input("\nEnter a number: "))
choice=int(input("\nWhich Option?(1/2)"))

if choice == 1 :
    print("Square:", square(num))
elif choice == 2 :
    print("Cube:", cube(num))
else:
    print("Invalid Choice")