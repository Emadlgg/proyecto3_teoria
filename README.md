# Proyecto 3 - Máquina de Turing para Cifrado César

## Estructura del Proyecto

```
Proyecto3_Cifrado_Cesar/
│
├── main.py                    # ⭐ PROGRAMA PRINCIPAL (ejecutar este)
├── maquina_turing.json        # Configuración de la máquina de Turing
├── encriptar.py               # Máquina de Turing para encriptar (standalone)
├── desencriptar.py            # Máquina de Turing para desencriptar (standalone)
└── README.md                  # Este archivo
```

## Descripción

Este proyecto implementa dos máquinas de Turing que simulan el cifrado y descifrado César:

1. **encriptar.py**: Máquina de Turing que encripta mensajes usando el cifrado César
2. **desencriptar.py**: Máquina de Turing que desencripta mensajes cifrados

## Características Importantes

### Restricciones Respetadas

La implementación respeta las restricciones de una máquina de Turing tradicional:

- ✅ Solo usa operaciones básicas: cambiar de estado, leer/escribir símbolos, mover cabezal
- ✅ No usa funciones externas (excepto lectura de entrada)
- ✅ Las operaciones aritméticas se implementan con operaciones primitivas de MT
- ✅ Usa comparaciones y ciclos para todas las operaciones

### Operaciones Implementadas con Primitivas de MT

- **Suma**: Usando incrementos sucesivos
- **Resta**: Usando decrementos sucesivos
- **Módulo**: Usando restas sucesivas hasta estar en rango
- **Conversiones**: Usando comparaciones con listas de símbolos

## Formato de Entrada

El formato de entrada es: `LLAVE#MENSAJE`

### Llave
- Puede ser numérica: `1`, `2`, ..., `27`
- Puede ser alfabética: `A` (equivale a 1), `B` (equivale a 2), ..., `Z` (equivale a 26)

### Separador
- El símbolo `#` separa la llave del mensaje

### Mensaje
- Solo letras mayúsculas (A-Z)
- Puede contener espacios y puntos
- Los espacios y puntos se mantienen sin encriptar

## Uso

### ⭐ MÉTODO RECOMENDADO - Usar el Menú Principal

```bash
python main.py
```

Este es el programa principal con menú interactivo que incluye:
- 🔒 **Encriptar mensajes**: Encripta cualquier mensaje con la llave que elijas
- 🔓 **Desencriptar mensajes**: Recupera el mensaje original
- 📋 **Ver ejemplos predefinidos**: 6 ejemplos listos para probar
- ℹ️ **Ver instrucciones**: Guía completa de uso
- ⚙️ **Ver configuración**: Detalles de la máquina de Turing
- 🧪 **Ejecutar pruebas**: Verifica que todo funcione correctamente

### Modo Independiente (Opcional)

Si prefieres usar los archivos por separado:

#### Encriptar un Mensaje

```bash
python encriptar.py
```

**Ejemplo de entrada:**
```
3#ROMA NO FUE CONSTRUIDA EN UN DIA.
```

**Salida esperada:**
```
URPD QR IXH FRQVWUXLGD HQ XQ GLD.
```

#### Desencriptar un Mensaje

```bash
python desencriptar.py
```

**Ejemplo de entrada:**
```
3#URPD QR IXH FRQVWUXLGD HQ XQ GLD.
```

**Salida esperada:**
```
ROMA NO FUE CONSTRUIDA EN UN DIA.
```

## Ejemplos de Prueba

### Ejemplo 1: Llave numérica
```
Entrada:  3#ROMA NO FUE CONSTRUIDA EN UN DIA.
Encriptado: URPD QR IXH FRQVWUXLGD HQ XQ GLD.
Desencriptado: ROMA NO FUE CONSTRUIDA EN UN DIA.
```

### Ejemplo 2: Llave alfabética
```
Entrada:  D#ROMA NO FUE CONSTRUIDA EN UN DIA.
Encriptado: URPD QR IXH FRQVWUXLGD HQ XQ GLD.
Desencriptado: ROMA NO FUE CONSTRUIDA EN UN DIA.
```

### Ejemplo 3: Mensaje simple
```
Entrada:  1#HOLA MUNDO
Encriptado: IPMB NVOEP
Desencriptado: HOLA MUNDO
```

### Ejemplo 4: Todo el alfabeto
```
Entrada:  Z#ABCDEFGHIJKLMNOPQRSTUVWXYZ
Encriptado: ZABCDEFGHIJKLMNOPQRSTUVWXY
Desencriptado: ABCDEFGHIJKLMNOPQRSTUVWXYZ
```

## Configuración de la Máquina

El archivo `maquina_turing.json` contiene:

- **estados**: Conjunto de estados de la máquina
- **alfabeto_input**: Símbolos que pueden aparecer en la entrada
- **alfabeto_cinta**: Símbolos que pueden estar en la cinta
- **estado_inicial**: Estado inicial de la máquina
- **estados_aceptacion**: Estados que indican aceptación
- **simbolo_blanco**: Símbolo que representa espacio vacío en la cinta

## Componentes de la Máquina de Turing

### Operaciones Básicas (Respetando restricciones de MT)

1. **leer_simbolo()**: Lee el símbolo en la posición actual
2. **escribir_simbolo(s)**: Escribe un símbolo en la posición actual
3. **mover_derecha()**: Mueve el cabezal una posición a la derecha
4. **mover_izquierda()**: Mueve el cabezal una posición a la izquierda

### Funciones Auxiliares (Implementadas solo con operaciones básicas)

- `es_digito()`: Verifica si es un dígito usando comparaciones
- `es_letra()`: Verifica si es una letra usando comparaciones
- `convertir_digito_a_numero()`: Convierte dígito a número con ciclos
- `convertir_letra_a_numero()`: Convierte letra a posición con ciclos
- `convertir_numero_a_letra()`: Convierte número a letra con índices
- `sumar()`: Suma usando incrementos sucesivos
- `restar()`: Resta usando decrementos sucesivos

### Proceso de Encriptación

1. Cargar la entrada en la cinta
2. Extraer y procesar la llave
3. Buscar el separador `#`
4. Para cada letra del mensaje:
   - Convertir letra a número (0-25)
   - Sumar la llave
   - Aplicar módulo 26
   - Convertir de vuelta a letra
5. Mantener espacios y puntos sin cambios

### Proceso de Desencriptación

1. Cargar la entrada en la cinta
2. Extraer y procesar la llave
3. Buscar el separador `#`
4. Para cada letra del mensaje encriptado:
   - Convertir letra a número (0-25)
   - Restar la llave
   - Aplicar módulo 26 (ajustando negativos)
   - Convertir de vuelta a letra
5. Mantener espacios y puntos sin cambios

## Requisitos

- Python 3.6 o superior
- No requiere librerías externas

## Notas Técnicas

1. La cinta se expande automáticamente si es necesario
2. El símbolo blanco (`_`) se usa para representar espacios vacíos
3. La implementación usa solo operaciones permitidas en una MT tradicional
4. No se usan funciones built-in de Python para operaciones aritméticas complejas
5. Todo se implementa con operaciones primitivas: comparaciones, ciclos, y movimientos

## Autor

Proyecto 3 - Teoría de la Computación 2025