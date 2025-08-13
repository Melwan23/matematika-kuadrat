a = int(input("a : "))
b = int(input("b : "))
c = int(input("c : "))

D = b**2 - 4*a*c 

if D < 0:
    print("Tidak ada akar real")
else:
    sqrt_D = D ** 0.5  # pangkat 0.5 = akar kuadrat
    x1 = (-b + sqrt_D) / (2*a)
    x2 = (-b - sqrt_D) / (2*a)
    print("x1 =", x1)
    print("x2 =", x2)