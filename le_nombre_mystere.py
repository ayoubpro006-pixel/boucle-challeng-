import random
nombre = int(input("guess a number between 1 and 1000 : " ))
secret = random.randint(1, 1000)
countr = 0
while nombre != secret:
    countr += 1
    if nombre < secret:
        print("too low")
    else:
        print("too high")
    nombre = int(input("guess a number between 1 and 1000 : " ))
print(f"you found the number in {countr} attempts")