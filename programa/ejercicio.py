""" 
nombre = "elias"
edad= 26
print(f"hola bienvenidos {nombre}  tu edad es: {edad}")


nombre = input("ingresa su nombre: ")
apellido = input("ingresa su apellido: ")

edad= int(input("mi edad es: "))

print(f"su nombre y apellido es : {nombre} {apellido} y su edad es:{edad}")
"""



#condicionales (if-else)
print("bienvenido, ingrese su edad")
numero= int(input("edad: "))

if numero > 18:
    print(f"es mayor de edad, puede ingresar: {numero}")
else: 
    print(f"es  menor de edad, no puede ingresar: {numero}")
