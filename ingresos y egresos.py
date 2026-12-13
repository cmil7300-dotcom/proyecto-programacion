#Programa de ingresos y egresos
#Definición de una variable para que no exista errores con la respuesta ingresada
def preguntar_si_no(pregunta):
    while True:
        respuesta = input("\n" + pregunta + " (Si/No): ").lower()
        if respuesta in ("si", "sí"):
            return "Si"
        if respuesta in ("no"):
            return "No"
        print(" Responda únicamente Si o No.")
#Datos de entrada e inicialización de acumuladores
print("Bienvenido al programa de control de ingresos y egresos")
print( "\n Ayudanos llenando la siguiente información ")
inversion= float(input("Ingrese la inversión del mes: "))
ingresosTotales= 0
egresosTotales= 0
numDias=0

#Ciclo que se realiza por día
nuevoDia= preguntar_si_no("¿Desea ingresar un nuevo día?") #Se inicia la variable para ocuparla en el ciclo
while nuevoDia =="Si": 
    ingresosDia= 0
    egresosDia= 0
    numClientes= 0

    #Ciclo por cliente
    nuevoCliente = preguntar_si_no("¿Desea ingresar un nuevo cliente?") #Se inicia la variable para ocuparla en el ciclo
    while nuevoCliente == "Si":
        pagoCliente= float(input("Cantidad pagada por el cliente: "))
        ingresosDia+= pagoCliente
        numClientes+= 1
        nuevoCliente= preguntar_si_no("¿Desea ingresar un nuevo cliente? ")
    #Ciclo que contabiliza los egresos
    nuevoEgreso= preguntar_si_no("¿Desea ingresar un nuevo egreso?") #Se inicia la variable para ocuparla en el ciclo
    while nuevoEgreso == "Si":
        cantidadEgreso= float(input("Ingrese la cantidad del egreso: "))
        egresosDia+= cantidadEgreso
        nuevoEgreso= preguntar_si_no("¿Desea ingresar un nuevo egreso? ") 
    #El programa muestra un resumen del día
    print("\nRESUMEN DEL DÍA")
    print("Número de clientes atendidos:", numClientes)
    print("Se ingresó al sistema: $", ingresosDia)
    print("Salió del sistema: $", egresosDia)
    print("El saldo del día es de: $", ingresosDia - egresosDia)

    # Operaciones para recaudar lo que ingrese y sale en el mes
    ingresosTotales+= ingresosDia
    egresosTotales+= egresosDia
    numDias+=1
    nuevoDia = preguntar_si_no("Desea ingresar un nuevo día: ")#Se repite la pregunta en el código para que no repita el ciclo
#Operación para conocer la utilidad
utilidad= ingresosTotales - egresosTotales - inversion

print("\n RESUMEN DEL MES")
print("Días registrados: ", numDias)
print("Total de ingresos: $", ingresosTotales)
print("Total de egresos: $", egresosTotales)
print("Inversión: $", inversion)

if utilidad < 0:
    print("Tiene pérdida, ya que su utilidad es de: $", utilidad)
elif utilidad > 0:
    print("Tiene ganancia, ya que su utilidad es de: $", utilidad)
else: 
    print("No hay ganancia ni pérdida, está en un punto de equilibrio")    