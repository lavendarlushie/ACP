def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter choice (1-2): "))
temp = float(input("Enter temperature: "))

if choice == 1:
    print("In Fahrenheit:", c_to_f(temp))
elif choice == 2:
    print("In Celsius:", f_to_c(temp))
else:
    print("Invalid choice")
