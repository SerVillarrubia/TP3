class Envío:
    def __init__(self, unalinea):
        id_orden = unalinea.strip().split('|')
        self.codigo_de_moneda_de_origen = id_orden[0]
        self.codigo_de_moneda_de_pago = id_orden[1]
        campo = id_orden[2].split(",")                  #Se ve horrible pero no se me
        self.identificador_de_pago = campo[0]           #ocurrió otra manera más
        self.identificador_de_destinatario = campo[1]   #elegante de hacerlo.
        self.nombre_del_destinatario = campo[2]
        self.tasa_de_conversion = float(campo[3])
        self.monto_nominal_a_enviar = float(campo[4])
        self.identificador_de_algrtm_de_comision = campo[5]
        self.identificador_de_algrtm_impositivo = campo[6]

if __name__ == '__main__':
    pass

