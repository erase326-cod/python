# variables constantes 
COMISION_OPERATIVA = 0.015
TASA = 0.5
PERCEPCION_IMPUESTO = 0.08

#variables 
contador_operaciones = 0

# primer registro y cotizacion de compra de dolares
usuario = input("usuario:")
saldo = float(input("ingresar saldo:"))
print(f"hola {usuario} su saldo actual es de: {saldo}")
cotizacion_dolar = float(input("ingrese el valor de cotizacion del dolar a la fecha:"))
print(f"puede comprar:{saldo // cotizacion_dolar} dolares")
resto = saldo % cotizacion_dolar
print(f"su saldo restante: {resto} pesos")
contador_operaciones = contador_operaciones + 1

# segundo registro, ingreso de dinero extra
print("por iregularidades en su pago le recomendamos ingresar dinero a su cuenta corriente")
ingreso_auxiliar = float(input("ingreso extra:"))
total = resto + ingreso_auxiliar
print(f"total:{total:.2f}")
contador_operaciones = contador_operaciones + 1

# tercer proceso, retiro de dinero
retiro = float(input("ingrese el monto que quiere retirar:"))
impuesto_comision_operativa = retiro * COMISION_OPERATIVA
retiro_mas_inpueto = (retiro * COMISION_OPERATIVA) + retiro
resto_en_cuenta = total - retiro_mas_inpueto
print(f"retiro mas comicion:{retiro_mas_inpueto}")
print(f"queda en cuenta {resto_en_cuenta}")
contador_operaciones = contador_operaciones + 1
 
# cuarto proceso, estimacion de rendimiento
print(f"con su monto en cuenta puede hacer un rendimiento diario del {TASA}%")
dias = int(input("ingrese cuanto dias desea invertir: "))
monto_proyectado = resto_en_cuenta * (1 + TASA / 100) ** dias
print(f"usted puede ganar: {monto_proyectado:.2f} en {dias} dias")
contador_operaciones = contador_operaciones + 1

# quinto registro pago de un factura
print("se a detectado una factura por pagar")
factura = float(input("ingrese el monto de la factura:"))
calculo_impuesto = factura * PERCEPCION_IMPUESTO
total_a_pagar = calculo_impuesto + factura
resto_nuevo = resto_en_cuenta - total_a_pagar
print(f"factura: ${factura}")
print(f"impuesto administrativo (8%): {calculo_impuesto}")
print(f"total a pagar: ${total_a_pagar}")
print(f"saldo en cuenta: ${resto_nuevo:.2f}")
contador_operaciones = contador_operaciones + 1

#comprobacion de saldo positivo 
saldo_positivo = resto_nuevo > 0
print(f"¿Saldo positivo?: {saldo_positivo} | Tipo de dato: {type(saldo_positivo)}")

# cotizacion en euros
cotizacion_euro = float(input("ingrese la cotizacion del euro actual:"))
cien_euros = cotizacion_euro * 100
cantidad_comprar_cien = resto_nuevo // cien_euros
resto_post_cotizacion = resto_nuevo % cien_euros 
print(f"puede comprar {cantidad_comprar_cien:.2f} billetes de 100 euros")
print(f"le queda en cuenta {resto_post_cotizacion:.2f}")
contador_operaciones = contador_operaciones + 1

# codigo de region, sucursal y caja
codigo_sucursal = int(input("ingrese codigo de region: "))
codigo_region = codigo_sucursal // 100
codigo_caja = codigo_sucursal % 100
print(f"usted esta en la reigon {codigo_sucursal}, en la sucursal {codigo_region}, y tiene la caja abilitada {codigo_caja}")
contador_operaciones = contador_operaciones + 1

costo_total_impuestos = impuesto_comision_operativa + calculo_impuesto
promedio_operativo = costo_total_impuestos / contador_operaciones
print(f"{contador_operaciones}, {promedio_operativo}")