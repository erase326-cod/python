# variables constantes 
COMISION_OPERATIVA = 0.015
TASA = 0.5

# primer registro y cotizacion de compra de dolares
usuario = input("usuario:")
saldo = float(input("ingresar saldo:"))
print(f"hola {usuario} su saldo actual es de: {saldo}")
cotizacion_dolar = float(input("ingrese el valor de cotizacion del dolar a la fecha:"))
print(f"puede comprar:{saldo // cotizacion_dolar} dolares")
resto = saldo % cotizacion_dolar
print(f"su saldo restante: {resto} pesos")

# segundo registro, ingreso de dinero extra
print("por iregularidades en su pago le recomendamos ingresar dinero a su cuenta corriente")
ingreso_auxiliar = float(input("ingreso extra:"))
total = resto + ingreso_auxiliar
print(f"total:{total:.2f}")

# tercer proceso, retiro de dinero
retiro = float(input("ingrese el monto que quiere retirar:"))
retiro_mas_inpueto = (retiro * COMISION_OPERATIVA) + retiro
resto_en_cuenta = total - retiro_mas_inpueto
print(f"retiro mas comicion:{retiro_mas_inpueto}")
print(f"queda en cuenta {resto_en_cuenta}")
 
# cuarto proceso, estimacion de rendimiento
print(f"con su monto en cuenta puede hacer un rendimiento diario del {TASA}%")
dias = int(input("ingrese cuanto dias desea invertir: "))
monto_proyectado = resto_en_cuenta * (1 + TASA / 100) ** dias
print(f"usted puede ganar: {monto_proyectado:.2f} en {dias} dias")
