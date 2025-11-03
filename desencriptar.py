"""
Máquina de Turing para Desencriptación con Cifrado César
Proyecto 3 - Teoría de la Computación 2025
"""

import json


class MaquinaTuringDesencriptar:
    def __init__(self, archivo_config):
        """Inicializa la máquina de Turing con la configuración"""
        with open(archivo_config, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        self.estados = config['estados']
        self.alfabeto_input = config['alfabeto_input']
        self.alfabeto_cinta = config['alfabeto_cinta']
        self.estado_inicial = config['estado_inicial']
        self.estados_aceptacion = config['estados_aceptacion']
        self.simbolo_blanco = config['simbolo_blanco']
        
        # Inicializar variables de la máquina
        self.cinta = []
        self.posicion = 0
        self.estado_actual = self.estado_inicial
        self.llave = 0
        
    def cargar_cinta(self, entrada):
        """Carga la entrada en la cinta"""
        self.cinta = list(entrada) + [self.simbolo_blanco] * 100
        self.posicion = 0
        self.estado_actual = self.estado_inicial
        
    def leer_simbolo(self):
        """Lee el símbolo actual de la cinta"""
        if self.posicion < 0 or self.posicion >= len(self.cinta):
            return self.simbolo_blanco
        return self.cinta[self.posicion]
    
    def escribir_simbolo(self, simbolo):
        """Escribe un símbolo en la posición actual"""
        if self.posicion >= len(self.cinta):
            self.cinta.extend([self.simbolo_blanco] * 100)
        self.cinta[self.posicion] = simbolo
    
    def mover_derecha(self):
        """Mueve el cabezal a la derecha"""
        self.posicion += 1
        if self.posicion >= len(self.cinta):
            self.cinta.extend([self.simbolo_blanco] * 100)
    
    def mover_izquierda(self):
        """Mueve el cabezal a la izquierda"""
        if self.posicion > 0:
            self.posicion -= 1
    
    def es_digito(self, simbolo):
        """Verifica si un símbolo es un dígito usando operaciones de MT"""
        digitos = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        for d in digitos:
            if simbolo == d:
                return True
        return False
    
    def es_letra(self, simbolo):
        """Verifica si un símbolo es una letra usando operaciones de MT"""
        letras = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                  'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        for letra in letras:
            if simbolo == letra:
                return True
        return False
    
    def convertir_digito_a_numero(self, simbolo):
        """Convierte un dígito a número usando comparaciones"""
        digitos = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        contador = 0
        for d in digitos:
            if simbolo == d:
                return contador
            contador += 1
        return 0
    
    def convertir_letra_a_numero(self, simbolo):
        """Convierte una letra a su posición (A=0, B=1, ..., Z=25)"""
        letras = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                  'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        posicion = 0
        for letra in letras:
            if simbolo == letra:
                return posicion
            posicion += 1
        return 0
    
    def convertir_numero_a_letra(self, numero):
        """Convierte un número a letra (0=A, 1=B, ..., 25=Z)"""
        letras = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                  'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        # Aplicar módulo 26 usando restas sucesivas
        while numero >= 26:
            numero -= 26
        while numero < 0:
            numero += 26
        return letras[numero]
    
    def sumar(self, a, b):
        """Suma dos números usando incrementos sucesivos"""
        resultado = a
        contador = 0
        while contador < b:
            resultado += 1
            contador += 1
        return resultado
    
    def restar(self, a, b):
        """Resta dos números usando decrementos sucesivos"""
        resultado = a
        contador = 0
        while contador < b:
            resultado -= 1
            contador += 1
        return resultado
    
    def extraer_llave(self):
        """Extrae y procesa la llave del inicio de la cinta"""
        # Leer primer símbolo
        self.posicion = 0
        primer_simbolo = self.leer_simbolo()
        
        # Si es un dígito de una cifra (1-9)
        if self.es_digito(primer_simbolo):
            self.llave = self.convertir_digito_a_numero(primer_simbolo)
            self.mover_derecha()
            
            # Verificar si hay un segundo dígito
            segundo_simbolo = self.leer_simbolo()
            if self.es_digito(segundo_simbolo):
                # Es un número de dos dígitos (10-27)
                self.llave = self.sumar(self.llave * 10, 
                                       self.convertir_digito_a_numero(segundo_simbolo))
                self.mover_derecha()
        
        # Si es una letra (A-Z representa 0-25, pero sumamos 1 para que A=1)
        elif self.es_letra(primer_simbolo):
            self.llave = self.sumar(self.convertir_letra_a_numero(primer_simbolo), 1)
            self.mover_derecha()
        
        # Asegurar que la llave esté en el rango válido (1-26)
        while self.llave > 26:
            self.llave -= 26
        while self.llave < 1:
            self.llave += 26
    
    def buscar_separador(self):
        """Busca el separador '#' y posiciona después de él"""
        while self.leer_simbolo() != '#' and self.leer_simbolo() != self.simbolo_blanco:
            self.mover_derecha()
        
        if self.leer_simbolo() == '#':
            self.mover_derecha()  # Posicionarse después del '#'
            # Saltar espacios después del separador
            while self.leer_simbolo() == ' ':
                self.mover_derecha()
    
    def desencriptar_mensaje(self):
        """Procesa y desencripta el mensaje"""
        mensaje_desencriptado = []
        
        while True:
            simbolo_actual = self.leer_simbolo()
            
            # Si llegamos al final o a un símbolo blanco, terminamos
            if simbolo_actual == self.simbolo_blanco:
                break
            
            # Si es una letra, la desencriptamos
            if self.es_letra(simbolo_actual):
                # Obtener posición de la letra encriptada (A=0, B=1, ..., Z=25)
                posicion_encriptada = self.convertir_letra_a_numero(simbolo_actual)
                
                # Aplicar el desplazamiento inverso: (posicion - llave) mod 26
                nueva_posicion = self.restar(posicion_encriptada, self.llave)
                
                # Ajustar si es negativo (aplicar módulo)
                while nueva_posicion < 0:
                    nueva_posicion += 26
                while nueva_posicion >= 26:
                    nueva_posicion -= 26
                
                # Convertir de vuelta a letra
                letra_desencriptada = self.convertir_numero_a_letra(nueva_posicion)
                mensaje_desencriptado.append(letra_desencriptada)
            
            # Si es espacio, punto u otro símbolo, lo mantenemos
            elif simbolo_actual == ' ' or simbolo_actual == '.':
                mensaje_desencriptado.append(simbolo_actual)
            
            # Mover a la siguiente posición
            self.mover_derecha()
        
        return ''.join(mensaje_desencriptado)
    
    def ejecutar(self, entrada):
        """Ejecuta la máquina de Turing completa"""
        # Cargar la entrada en la cinta
        self.cargar_cinta(entrada)
        
        # Paso 1: Extraer la llave
        self.extraer_llave()
        
        # Paso 2: Buscar el separador
        self.buscar_separador()
        
        # Paso 3: Desencriptar el mensaje
        resultado = self.desencriptar_mensaje()
        
        return resultado


def main():
    """Función principal"""
    print("=" * 60)
    print("MÁQUINA DE TURING - DESENCRIPTACIÓN CIFRADO CÉSAR")
    print("=" * 60)
    
    # Crear la máquina de Turing
    mt = MaquinaTuringDesencriptar('maquina_turing.json')
    
    # Ejemplos de prueba (mensajes encriptados)
    ejemplos = [
        "3#URPD QR IXH FRQVWUXLGD HQ XQ GLD.",
        "D#URPD QR IXH FRQVWUXLGD HQ XQ GLD.",
        "1#IPMB NVOEP",
        "5#UWTDJHYT IJ YJTWFD IJ QF HTRUZYFHNTS",
        "Z#ZABCDEFGHIJKLMNOPQRSTUVWXY"
    ]
    
    print("\nEjemplos de Desencriptación:\n")
    
    for i, entrada in enumerate(ejemplos, 1):
        print(f"Ejemplo {i}:")
        print(f"  Entrada:  {entrada}")
        
        # Ejecutar la máquina
        salida = mt.ejecutar(entrada)
        
        print(f"  Salida:   {salida}")
        print()
    
    print("=" * 60)
    
    # Permitir entrada del usuario
    print("\n¿Desea desencriptar un mensaje personalizado? (s/n): ", end="")
    respuesta = input().strip().lower()
    
    if respuesta == 's':
        print("\nIngrese el mensaje encriptado a desencriptar (formato: LLAVE#MENSAJE):")
        print("Ejemplo: 3#URPD QR IXH")
        entrada_usuario = input().strip().upper()
        
        resultado = mt.ejecutar(entrada_usuario)
        print(f"\nMensaje desencriptado: {resultado}")


if __name__ == "__main__":
    main()