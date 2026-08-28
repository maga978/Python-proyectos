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
"""print("bienvenido, ingrese su edad")
numero= int(input("edad: "))

if numero > 18:
    print(f"es mayor de edad, puede ingresar: {numero}")
else: 
    print(f"es  menor de edad, no puede ingresar: {numero}")
"""

#condicionales ultiples y operadores
"""
and: su uso es cuando se cumplen las dos condiciones
or: su uso es cuando se cumple o una condicion u otra
not: su uso es para negar una condicion


saldo_disponible=1500
tienda_abierta= True
costo_producto=1000
costo_ingresado= int(input("ingrese el costo del producto: "))


if tienda_abierta and saldo_disponible >= costo_ingresado :
    print("compra exitosa")
else:
    print("no se puede realizar la compra")

"""
import datetime
#Libreria datetima
""" 
fecha_creada= datetime.date(2024, 8, 27)
fechaYhoracreada= datetime.datetime(2026,2,27,17,40)
fechaYhora = datetime.datetime.now()
fecha=datetime.date.today()

print(f"la fecha creada es: {fecha_creada}")
print(f"la fecha y hora creada es: {fechaYhoracreada}")
print(f"la fecha es: {fecha}")
print(f"la hora y fecha actual es: {fechaYhora}")

fechaActual=datetime.datetime.now()
fechaActual = fechaActual + datetime.timedelta(days=1) #timedelta+. te muestra las diferentes opciones que se pueden hacer
fechaActual=fechaActual + datetime.timedelta(hours=2)
fechaActual=fechaActual + datetime.timedelta(minutes=20)
print(fechaActual) 
"""
fechaEntexto="2026-8-27"
#strptime  parse (Analizar): Convierte un texto (string) a fecha (datetime).
fechaParseada= datetime.datetime.strptime(fechaEntexto,"%Y-%m-%d")
print(fechaParseada)
#strftime  format (Formatear): Convierte una fecha (datetime) a texto (string).

fechaParseada= datetime.datetime.strftime(fechaParseada,"%Y-%m-%d")
print(fechaParseada)


