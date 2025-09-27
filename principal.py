#################################################
# TRABAJO PRÁCTICO N°3 [AED - 1K9]
# INTEGRANTES:
# Sergio A. Villarrubia - 413830
# Amato, Marcos Adrian - 87769
# Laje Auchter Felicitas - 420631
#################################################

from metodos import Envío

def menu(): #Es el menú, no hay mucho que agregar
    print(' == MENÚ == ')  #
    print('1) Cargar Envíos')
    print('2) Mostrar Resultados')
    print('0) Salir\n')
    opcionelegida = validaropcion()
    return opcionelegida

def validaropcion():
    opcionelegida = int(input('Ingrese opción: '))
    while opcionelegida not in [1, 2, 0]:
        print('Opcion inválida.')
        opcionelegida = int(input('Ingrese opción: '))
    return opcionelegida

def calculo_de_comisiones(moneda, monto_nominal):
    comisión = 0.0
    if moneda == 1: #ARS
        comisión = (monto_nominal * 9) / 100
        return comisión

    elif moneda == 2: #USD
        if monto_nominal < 50000:
            comisión = 0
        elif 50000 <= monto_nominal < 80000:
            comisión = (monto_nominal * 5) / 100
        elif monto_nominal > 80000:
            comisión = (monto_nominal * 7.8) / 100
        return comisión

    elif moneda == 3: #EUR GBP
        if monto_nominal > 25000:
            comisión = (monto_nominal * 6) / 100
        return comisión

    elif moneda == 4: #JPY
        if monto_nominal <= 100000:
            comisión = 500
        elif monto_nominal > 100000:
            comisión = 1000
        return comisión

    elif moneda == 5: #ARS GRANDE
        if monto_nominal < 500000:
            comisión = 0
        elif monto_nominal >= 500000:
            comisión = (monto_nominal * 7) / 100
            if comisión > 50000:
                comisión = 50000
        return comisión
    return comisión

def calculo_de_impuestos(id_impuestos, monto_base):
    impuesto = 0
    if id_impuestos == 1:
        if monto_base > 300000:
            excedente = monto_base - 300000
            impuesto = (excedente*25) / 100
    elif id_impuestos == 2:
        if monto_base < 50000:
            impuesto = 50
        elif monto_base >= 50000:
            impuesto = 100
    elif id_impuestos == 3:
        impuesto = (monto_base*3) / 100
    return impuesto

def programa_ordendepago():
    envios_cargados = envios_moneda_origen_diff_mon_pago = 0
    porc_prom_comisiones = id_pago_orden_con_mas_desc = None
    sumador_porc_prom_com = 0
    monto_final_orden_r2p2 = 0
    envios = open('envios.csv', 'r')
    mayor_descuento = 0

    for orden in envios:
        un_envío = Envío(orden)
        envios_cargados += 1 #Me emocioné mucho cuando funcionó! r1.1
        moneda = int(un_envío.codigo_de_moneda_de_origen)
        monto_nominal = int(un_envío.monto_nominal_a_enviar)
        id_impuestos = int(un_envío.identificador_de_algrtm_impositivo)
        montofijo = 100

        if un_envío.codigo_de_moneda_de_origen != un_envío.codigo_de_moneda_de_pago:
            envios_moneda_origen_diff_mon_pago += 1         #r1.2

        comisión = calculo_de_comisiones(moneda, monto_nominal)
        monto_base = monto_nominal - comisión

        porcentaje_comision = (comisión / monto_nominal) * 100
        sumador_porc_prom_com += porcentaje_comision
        if un_envío.codigo_de_moneda_de_origen in ["GBP", "EUR"]:
            monto_base -= montofijo

        monto_final = monto_nominal - (calculo_de_impuestos(id_impuestos, monto_base))
        descuento_total = monto_nominal - monto_final
        porcentaje_descuento = (descuento_total / monto_nominal) * 100

        if mayor_descuento < porcentaje_descuento:
            mayor_descuento = porcentaje_descuento
            id_pago_orden_con_mas_desc = un_envío.identificador_de_pago

    porc_prom_comisiones = sumador_porc_prom_com / envios_cargados #r2p1



    envios.close()
    opcion = menu()
    if opcion == 0:
        pass    # Esta opción no está realmente usada, es más para darle una "elocuencia"
                # al código
    elif opcion == 1:
        print('r1.1:', envios_cargados)  # Cantidad de envíos leídos y cargados en el vector.
        print('r1.2:', envios_moneda_origen_diff_mon_pago)
        # Cantidad de envíos leídos donde la moneda de origen es diferente a la moneda de pago.
    elif opcion == 2:
        print('r2.1:', round(porc_prom_comisiones, 2))
        # Porcentaje promedio que se cobró en concepto de comisiones (porcentaje del
        # monto de las comisiones calculadas, respecto al monto nominal). Por ejemplo, si la
        # comisión es $100 sobre una orden con monto nominal de $1.000, la comisión para esa
        # orden fue del 10%.
        print('r2.2:', id_pago_orden_con_mas_desc)
        # El identificador de pago de la orden que tuvo mayor porcentaje de descuento
        #(considerando comisiones e impuestos).
        print('r2.3:', monto_final_orden_r2p2)# Monto final correspondiente a la orden del resultado r2.2.
        print('r2.4:')
        # El identificador de pago de la primera orden generada para cada combinación de
        # moneda origen y moneda destino.

if __name__ == '__main__':
    programa_ordendepago()
