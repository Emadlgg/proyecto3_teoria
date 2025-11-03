"""
Máquina de Turing para Cifrado César - Menú Principal
Proyecto 3 - Teoría de la Computación 2025
"""

import json
import os


class MaquinaTuringCesar:
    """Clase base para las máquinas de Turing de cifrado César"""
    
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
        self.posicion = 0
        primer_simbolo = self.leer_simbolo()
        
        if self.es_digito(primer_simbolo):
            self.llave = self.convertir_digito_a_numero(primer_simbolo)
            self.mover_derecha()
            
            segundo_simbolo = self.leer_simbolo()
            if self.es_digito(segundo_simbolo):
                self.llave = self.sumar(self.llave * 10, 
                                       self.convertir_digito_a_numero(segundo_simbolo))
                self.mover_derecha()
        
        elif self.es_letra(primer_simbolo):
            self.llave = self.sumar(self.convertir_letra_a_numero(primer_simbolo), 1)
            self.mover_derecha()
        
        while self.llave > 26:
            self.llave -= 26
        while self.llave < 1:
            self.llave += 26
    
    def buscar_separador(self):
        """Busca el separador '#' y posiciona después de él"""
        while self.leer_simbolo() != '#' and self.leer_simbolo() != self.simbolo_blanco:
            self.mover_derecha()
        
        if self.leer_simbolo() == '#':
            self.mover_derecha()
            while self.leer_simbolo() == ' ':
                self.mover_derecha()


class MaquinaTuringEncriptar(MaquinaTuringCesar):
    """Máquina de Turing para encriptar mensajes"""
    
    def encriptar_mensaje(self):
        """Procesa y encripta el mensaje"""
        mensaje_encriptado = []
        
        while True:
            simbolo_actual = self.leer_simbolo()
            
            if simbolo_actual == self.simbolo_blanco:
                break
            
            if self.es_letra(simbolo_actual):
                posicion_original = self.convertir_letra_a_numero(simbolo_actual)
                nueva_posicion = self.sumar(posicion_original, self.llave)
                while nueva_posicion >= 26:
                    nueva_posicion -= 26
                
                letra_encriptada = self.convertir_numero_a_letra(nueva_posicion)
                mensaje_encriptado.append(letra_encriptada)
            
            elif simbolo_actual == ' ' or simbolo_actual == '.':
                mensaje_encriptado.append(simbolo_actual)
            
            self.mover_derecha()
        
        return ''.join(mensaje_encriptado)
    
    def ejecutar(self, entrada):
        """Ejecuta la máquina de Turing completa para encriptar"""
        self.cargar_cinta(entrada)
        self.extraer_llave()
        self.buscar_separador()
        resultado = self.encriptar_mensaje()
        return resultado


class MaquinaTuringDesencriptar(MaquinaTuringCesar):
    """Máquina de Turing para desencriptar mensajes"""
    
    def desencriptar_mensaje(self):
        """Procesa y desencripta el mensaje"""
        mensaje_desencriptado = []
        
        while True:
            simbolo_actual = self.leer_simbolo()
            
            if simbolo_actual == self.simbolo_blanco:
                break
            
            if self.es_letra(simbolo_actual):
                posicion_encriptada = self.convertir_letra_a_numero(simbolo_actual)
                nueva_posicion = self.restar(posicion_encriptada, self.llave)
                
                while nueva_posicion < 0:
                    nueva_posicion += 26
                while nueva_posicion >= 26:
                    nueva_posicion -= 26
                
                letra_desencriptada = self.convertir_numero_a_letra(nueva_posicion)
                mensaje_desencriptado.append(letra_desencriptada)
            
            elif simbolo_actual == ' ' or simbolo_actual == '.':
                mensaje_desencriptado.append(simbolo_actual)
            
            self.mover_derecha()
        
        return ''.join(mensaje_desencriptado)
    
    def ejecutar(self, entrada):
        """Ejecuta la máquina de Turing completa para desencriptar"""
        self.cargar_cinta(entrada)
        self.extraer_llave()
        self.buscar_separador()
        resultado = self.desencriptar_mensaje()
        return resultado


class MenuPrincipal:
    """Clase para manejar el menú principal del programa"""
    
    def __init__(self):
        self.archivo_config = 'maquina_turing.json'
        self.mt_encriptar = None
        self.mt_desencriptar = None
        self.ejemplos_encriptacion = [
            {
                'descripcion': 'Ejemplo del proyecto (llave 3)',
                'entrada': '3#ROMA NO FUE CONSTRUIDA EN UN DIA.',
                'salida': 'URPD QR IXH FRQVWUXLGD HQ XQ GLD.'
            },
            {
                'descripcion': 'Ejemplo con llave alfabética (D = 3)',
                'entrada': 'D#ROMA NO FUE CONSTRUIDA EN UN DIA.',
                'salida': 'URPD QR IXH FRQVWUXLGD HQ XQ GLD.'
            },
            {
                'descripcion': 'Mensaje simple (llave 1)',
                'entrada': '1#HOLA MUNDO',
                'salida': 'IPMB NVOEP'
            },
            {
                'descripcion': 'Proyecto de universidad (llave 5)',
                'entrada': '5#PROYECTO DE TEORIA DE LA COMPUTACION',
                'salida': 'UWTDJHYT IJ YJTWFD IJ QF HTRUZYFHNTS'
            },
            {
                'descripcion': 'Todo el alfabeto (llave Z = 26)',
                'entrada': 'Z#ABCDEFGHIJKLMNOPQRSTUVWXYZ',
                'salida': 'ZABCDEFGHIJKLMNOPQRSTUVWXY'
            },
            {
                'descripcion': 'Mensaje motivacional (llave 7)',
                'entrada': '7#EL EXITO ES LA SUMA DE PEQUEÑOS ESFUERZOS.',
                'salida': 'LS LEPTV LZ SH ZBTH KL WLXBLUVZ LZMBLYAVZ.'
            }
        ]
        
        self.ejemplos_desencriptacion = [
            {
                'descripcion': 'Ejemplo del proyecto (llave 3)',
                'entrada': '3#URPD QR IXH FRQVWUXLGD HQ XQ GLD.',
                'salida': 'ROMA NO FUE CONSTRUIDA EN UN DIA.'
            },
            {
                'descripcion': 'Mensaje secreto (llave 1)',
                'entrada': '1#IPMB NVOEP',
                'salida': 'HOLA MUNDO'
            },
            {
                'descripcion': 'Código cifrado (llave 5)',
                'entrada': '5#UWTDJHYT IJ YJTWFD IJ QF HTRUZYFHNTS',
                'salida': 'PROYECTO DE TEORIA DE LA COMPUTACION'
            },
            {
                'descripcion': 'Alfabeto rotado (llave Z = 26)',
                'entrada': 'Z#ZABCDEFGHIJKLMNOPQRSTUVWXY',
                'salida': 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            },
            {
                'descripcion': 'Mensaje encriptado (llave 7)',
                'entrada': '7#LS LEPTV LZ SH ZBTH KL WLXBLUVZ LZMBLYAVZ.',
                'salida': 'EL EXITO ES LA SUMA DE PEQUEÑOS ESFUERZOS.'
            },
            {
                'descripcion': 'Frase oculta (llave 10)',
                'entrada': '10#BOCDON NO COMKBSXO COB OV RSOXKY.',
                'salida': 'TURING NO COMPITIO CON EL TIEMPO.'
            }
        ]
    
    def inicializar_maquinas(self):
        """Inicializa las máquinas de Turing"""
        try:
            self.mt_encriptar = MaquinaTuringEncriptar(self.archivo_config)
            self.mt_desencriptar = MaquinaTuringDesencriptar(self.archivo_config)
            return True
        except FileNotFoundError:
            print("\nERROR: No se encontro el archivo 'maquina_turing.json'")
            print("Asegurate de que el archivo este en el mismo directorio.")
            return False
    
    def limpiar_pantalla(self):
        """Limpia la pantalla de la consola"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_encabezado(self):
        """Muestra el encabezado del programa"""
        print("=" * 70)
        print("MÁQUINA DE TURING - CIFRADO CÉSAR".center(70))
        print("Proyecto 3 - Teoría de la Computación 2025".center(70))
        print("=" * 70)
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal"""
        print("\nMENU PRINCIPAL")
        print("-" * 70)
        print("  1. Encriptar un mensaje")
        print("  2. Desencriptar un mensaje")
        print("  3. Ver ejemplos predefinidos")
        print("  4. Ver instrucciones de uso")
        print("  5. Ver configuracion de la maquina")
        print("  6. Ejecutar pruebas completas")
        print("  7. Salir")
        print("-" * 70)
    
    def pausar(self):
        """Pausa la ejecución hasta que el usuario presione Enter"""
        input("\nPresiona ENTER para continuar...")
    
    def encriptar_mensaje(self):
        """Opción 1: Encriptar un mensaje"""
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        print("\nENCRIPTAR MENSAJE")
        print("-" * 70)
        print("Formato de entrada: LLAVE#MENSAJE")
        print("Llave: puede ser numerica (1-27) o alfabetica (A-Z)")
        print("Ejemplos: 3#HOLA MUNDO  o  D#HOLA MUNDO")
        print("-" * 70)
        
        entrada = input("\nIngresa el mensaje a encriptar: ").strip().upper()
        
        if not entrada or '#' not in entrada:
            print("\nError: Formato invalido. Debe incluir el simbolo '#'")
            self.pausar()
            return
        
        print("\nProcesando...")
        resultado = self.mt_encriptar.ejecutar(entrada)
        
        print("\nRESULTADO")
        print("-" * 70)
        print(f"Entrada:     {entrada}")
        print(f"Encriptado:  {resultado}")
        print("-" * 70)
        
        self.pausar()
    
    def desencriptar_mensaje(self):
        """Opción 2: Desencriptar un mensaje"""
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        print("\nDESENCRIPTAR MENSAJE")
        print("-" * 70)
        print("Formato de entrada: LLAVE#MENSAJE_ENCRIPTADO")
        print("Usa la misma llave que se uso para encriptar")
        print("Ejemplo: 3#URPD QR IXH")
        print("-" * 70)
        
        entrada = input("\nIngresa el mensaje encriptado a desencriptar: ").strip().upper()
        
        if not entrada or '#' not in entrada:
            print("\nError: Formato invalido. Debe incluir el simbolo '#'")
            self.pausar()
            return
        
        print("\nProcesando...")
        resultado = self.mt_desencriptar.ejecutar(entrada)
        
        print("\nRESULTADO")
        print("-" * 70)
        print(f"Entrada:       {entrada}")
        print(f"Desencriptado: {resultado}")
        print("-" * 70)
        
        self.pausar()
    
    def ver_ejemplos(self):
        """Opción 3: Ver ejemplos predefinidos"""
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        print("\nEJEMPLOS PREDEFINIDOS")
        print("-" * 70)
        print("Selecciona el tipo de ejemplos:")
        print("  1. Ejemplos de ENCRIPTACION")
        print("  2. Ejemplos de DESENCRIPTACION")
        print("  3. Ver ambos tipos")
        print("  4. Volver al menu principal")
        print("-" * 70)
        
        opcion = input("\nSelecciona una opcion (1-4): ").strip()
        
        if opcion == '4':
            return
        
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        
        if opcion == '1' or opcion == '3':
            print("\nEJEMPLOS DE ENCRIPTACION")
            print("-" * 70)
            
            for i, ejemplo in enumerate(self.ejemplos_encriptacion, 1):
                print(f"\nEjemplo {i}: {ejemplo['descripcion']}")
                print(f"  Original:   {ejemplo['entrada']}")
                print(f"  Encriptado: {ejemplo['salida']}")
            
            print("-" * 70)
        
        if opcion == '2' or opcion == '3':
            if opcion == '3':
                print()
            
            print("\nEJEMPLOS DE DESENCRIPTACION")
            print("-" * 70)
            
            for i, ejemplo in enumerate(self.ejemplos_desencriptacion, 1):
                print(f"\nEjemplo {i}: {ejemplo['descripcion']}")
                print(f"  Encriptado:   {ejemplo['entrada']}")
                print(f"  Desencriptado: {ejemplo['salida']}")
            
            print("-" * 70)
        
        if opcion not in ['1', '2', '3']:
            print("\nError: Opcion invalida")
            self.pausar()
            return
        
        print("\n¿Deseas probar alguno de estos ejemplos? (s/n): ", end="")
        respuesta = input().strip().lower()
        
        if respuesta == 's':
            print("\n¿Que deseas probar? (1=Encriptar / 2=Desencriptar): ", end="")
            tipo = input().strip()
            
            if tipo == '1':
                ejemplos = self.ejemplos_encriptacion
                print(f"\nIngresa el numero del ejemplo de encriptacion (1-{len(ejemplos)}): ", end="")
                try:
                    num = int(input().strip())
                    if 1 <= num <= len(ejemplos):
                        ejemplo = ejemplos[num - 1]
                        
                        print("\nEncriptando...")
                        resultado = self.mt_encriptar.ejecutar(ejemplo['entrada'])
                        
                        print("\nRESULTADOS DE LA PRUEBA")
                        print("-" * 70)
                        print(f"Original:   {ejemplo['entrada']}")
                        print(f"Encriptado: {resultado}")
                        print(f"Esperado:   {ejemplo['salida']}")
                        print(f"Coincide:   {'SI' if resultado == ejemplo['salida'] else 'NO'}")
                        print("-" * 70)
                    else:
                        print("\nError: Numero invalido")
                except ValueError:
                    print("\nError: Entrada invalida")
            
            elif tipo == '2':
                ejemplos = self.ejemplos_desencriptacion
                print(f"\nIngresa el numero del ejemplo de desencriptacion (1-{len(ejemplos)}): ", end="")
                try:
                    num = int(input().strip())
                    if 1 <= num <= len(ejemplos):
                        ejemplo = ejemplos[num - 1]
                        
                        print("\nDesencriptando...")
                        resultado = self.mt_desencriptar.ejecutar(ejemplo['entrada'])
                        
                        print("\nRESULTADOS DE LA PRUEBA")
                        print("-" * 70)
                        print(f"Encriptado:   {ejemplo['entrada']}")
                        print(f"Desencriptado: {resultado}")
                        print(f"Esperado:     {ejemplo['salida']}")
                        print(f"Coincide:     {'SI' if resultado == ejemplo['salida'] else 'NO'}")
                        print("-" * 70)
                    else:
                        print("\nError: Numero invalido")
                except ValueError:
                    print("\nError: Entrada invalida")
            else:
                print("\nError: Opcion invalida")
        
        self.pausar()
    
    def ver_instrucciones(self):
        """Opción 4: Ver instrucciones de uso"""
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        print("\nINSTRUCCIONES DE USO")
        print("=" * 70)
        
        print("\nFORMATO DE ENTRADA:")
        print("  LLAVE#MENSAJE")
        
        print("\nLLAVE:")
        print("  - Numerica: 1, 2, 3, ..., 27")
        print("  - Alfabetica: A (=1), B (=2), ..., Z (=26)")
        
        print("\nSEPARADOR:")
        print("  - El simbolo '#' separa la llave del mensaje")
        
        print("\nMENSAJE:")
        print("  - Solo letras mayusculas (A-Z)")
        print("  - Puede contener espacios y puntos")
        print("  - Los espacios y puntos NO se encriptan")
        
        print("\nEJEMPLOS VALIDOS:")
        print("  - 3#HOLA MUNDO")
        print("  - D#ROMA NO FUE CONSTRUIDA EN UN DIA.")
        print("  - 15#PROYECTO DE COMPUTACION")
        print("  - Z#ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        
        print("\nCOMO FUNCIONA EL CIFRADO CESAR:")
        print("  - Cada letra se desplaza K posiciones en el alfabeto")
        print("  - Si k=3: A->D, B->E, C->F, ..., X->A, Y->B, Z->C")
        print("  - El desplazamiento es circular (modulo 26)")
        
        print("=" * 70)
        self.pausar()
    
    def ver_configuracion(self):
        """Opción 5: Ver configuración de la máquina"""
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        print("\nCONFIGURACION DE LA MAQUINA DE TURING")
        print("=" * 70)
        
        try:
            with open(self.archivo_config, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            print(f"\nESTADOS (Q):")
            print(f"  Total: {len(config['estados'])} estados")
            print(f"  Inicial: {config['estado_inicial']}")
            print(f"  Aceptacion: {', '.join(config['estados_aceptacion'])}")
            
            print(f"\nALFABETO DE ENTRADA (Sigma):")
            print(f"  {len(config['alfabeto_input'])} simbolos: A-Z, 0-9, espacios, puntos, #")
            
            print(f"\nALFABETO DE CINTA (Gamma):")
            print(f"  {len(config['alfabeto_cinta'])} simbolos (incluye simbolos auxiliares)")
            
            print(f"\nSIMBOLO BLANCO: {config['simbolo_blanco']}")
            
            print(f"\nOPERACIONES IMPLEMENTADAS:")
            print("  - Lectura de simbolos")
            print("  - Escritura de simbolos")
            print("  - Movimiento derecha/izquierda")
            print("  - Suma (incrementos sucesivos)")
            print("  - Resta (decrementos sucesivos)")
            print("  - Modulo (restas sucesivas)")
            print("  - Conversion letra <-> numero")
            
            print("=" * 70)
        except Exception as e:
            print(f"\nError al leer la configuracion: {str(e)}")
            print("=" * 70)
        
        self.pausar()
    
    def ejecutar_pruebas(self):
        """Opción 6: Ejecutar pruebas completas"""
        self.limpiar_pantalla()
        self.mostrar_encabezado()
        print("\nEJECUTANDO PRUEBAS COMPLETAS")
        print("=" * 70)
        
        pruebas_exitosas = 0
        pruebas_totales = 0
        
        # Pruebas de encriptación
        print("\nPRUEBAS DE ENCRIPTACION:")
        print("-" * 70)
        
        for i, ejemplo in enumerate(self.ejemplos_encriptacion, 1):
            pruebas_totales += 1
            print(f"Prueba {i}: {ejemplo['descripcion']}")
            
            resultado = self.mt_encriptar.ejecutar(ejemplo['entrada'])
            
            if resultado == ejemplo['salida']:
                print("  Estado: EXITOSA (resultado correcto)")
                pruebas_exitosas += 1
            else:
                print("  Estado: FALLIDA")
            print()
        
        # Pruebas de desencriptación
        print("PRUEBAS DE DESENCRIPTACION:")
        print("-" * 70)
        
        for i, ejemplo in enumerate(self.ejemplos_desencriptacion, 1):
            pruebas_totales += 1
            print(f"Prueba {i}: {ejemplo['descripcion']}")
            
            resultado = self.mt_desencriptar.ejecutar(ejemplo['entrada'])
            
            if resultado == ejemplo['salida']:
                print("  Estado: EXITOSA (resultado correcto)")
                pruebas_exitosas += 1
            else:
                print("  Estado: FALLIDA")
            print()
        
        # Pruebas de ida y vuelta (encriptar y luego desencriptar)
        print("PRUEBAS DE IDA Y VUELTA:")
        print("-" * 70)
        
        for i, ejemplo in enumerate(self.ejemplos_encriptacion[:3], 1):
            pruebas_totales += 1
            print(f"Prueba {i}: Encriptar y desencriptar")
            
            # Encriptar
            encriptado = self.mt_encriptar.ejecutar(ejemplo['entrada'])
            # Desencriptar
            llave = ejemplo['entrada'].split('#')[0]
            desencriptado = self.mt_desencriptar.ejecutar(f"{llave}#{encriptado}")
            
            mensaje_original = ejemplo['entrada'].split('#')[1]
            if desencriptado == mensaje_original:
                print("  Estado: EXITOSA (recupera mensaje original)")
                pruebas_exitosas += 1
            else:
                print("  Estado: FALLIDA")
            print()
        
        print("=" * 70)
        print(f"RESUMEN: {pruebas_exitosas}/{pruebas_totales} pruebas exitosas")
        porcentaje = (pruebas_exitosas/pruebas_totales)*100 if pruebas_totales > 0 else 0
        print(f"Porcentaje de exito: {porcentaje:.1f}%")
        print("=" * 70)
        
        self.pausar()
    
    def ejecutar(self):
        """Ejecuta el menú principal"""
        if not self.inicializar_maquinas():
            return
        
        while True:
            self.limpiar_pantalla()
            self.mostrar_encabezado()
            self.mostrar_menu_principal()
            
            opcion = input("\nSelecciona una opción (1-7): ").strip()
            
            if opcion == '1':
                self.encriptar_mensaje()
            elif opcion == '2':
                self.desencriptar_mensaje()
            elif opcion == '3':
                self.ver_ejemplos()
            elif opcion == '4':
                self.ver_instrucciones()
            elif opcion == '5':
                self.ver_configuracion()
            elif opcion == '6':
                self.ejecutar_pruebas()
            elif opcion == '7':
                self.limpiar_pantalla()
                self.mostrar_encabezado()
                print("\n")
                print("=" * 70)
                print("Gracias por usar el Cifrado Cesar - Maquina de Turing".center(70))
                print("Proyecto 3 - Teoria de la Computacion 2025".center(70))
                print("=" * 70)
                print("\n")
                break
            else:
                print("\nError: Opcion invalida. Por favor, selecciona un numero del 1 al 7.")
                self.pausar()


def main():
    """Función principal del programa"""
    menu = MenuPrincipal()
    menu.ejecutar()


if __name__ == "__main__":
    main()