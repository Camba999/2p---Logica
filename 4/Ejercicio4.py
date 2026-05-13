x = int(input("Ingrese años de servicio :"))
y = float(input("Ingrese sueldo base :"))

if x < 0:
    print("NO VALIDO")
elif (x>=10) or (y <=2500):
    print("Bono del 20% :", y * 1.20)
elif (x>=5) or (y <= 5000):
    print("Bono del 10% :", y * 1.10)
else:
    print("Bono del 5% :", y * 1.05)