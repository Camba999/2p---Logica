clave = "Python2026"
x = input("Ingrese clave para acceder :")

while x != clave:
    print("Acceso denegado")
    x = input("Ingrese clave :")
else:
    print("Acceso concedido")