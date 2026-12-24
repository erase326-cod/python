usuario = input("usuario:")
saldo = float(input("ingresar salodo:"))
print(f"hola {usuario} su saldo actual es de: {saldo}")
cotizacion_dolar = float(input("ingrese el valor de cotizacion del dolar a la fecha:"))
print(f"puede comprar:{saldo // cotizacion_dolar} dolares")
resto = saldo % cotizacion_dolar
print(f"su saldo restante: {resto} pesos")
print("por iregularidades en su pago le recomendamos ingresar dinero a su cuenta corriente")
ingreso_auxiliar = float(input("ingreso extra:"))
total = resto + ingreso_auxiliar
print(f"total:{total:.2f}")