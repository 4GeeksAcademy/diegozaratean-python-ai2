#//console.# Operaciones Aritméticas Básicas

print('hola')
suma = 10 + 5            # 15
print(suma)
resta = 10 - 3           # 7
multiplicacion = 4 * 2    # 8
division = 10 / 2        # 5.0 (Retorna float)
division_entera = 10 // 3 # 3
modulo = 10 % 3          # 1 (Residuo de la división)


edad = 25
nombre = 'spiderman' 
print('hola ' + nombre ) 
print('tengo  ' + str(edad) ) 

saludo = f"Hola {nombre}, tienes {edad} años."
print(saludo)

# Declaración de la función
def saludar(nombre_usuario):
    return f"¡Bienvenido(a), {nombre_usuario}!"

# Ejecución o llamada a la función
mensaje = saludar("Carlos")
print(mensaje)


def saludar():
    print('estoy saludando')

    print(1)
    print(2)
print(3)
print(4)
print(5)



saludar()

contador = 0

while contador < 3:
    print(contador)
    contador += 1

lenguajes = ["Python", "JS",'go','Typescript']

for item in lenguajes:
    print(item)    




# 1. Lista vacía
lista_vacia = []

# 2. Lista homogénea (mismo tipo)
frutas = ["manzana", "banana", "cereza"]

# 3. Lista heterogénea (múltiples tipos)
usuario = ["Diego", 28, True, 182.5]
print(frutas)

lenguajes = ["Python", "JavaScript", "C++", "Java"]

# Acceso positivo y negativo
print(lenguajes[0])   # "Python" (Primero)
print(lenguajes[-1])  # "Java" (Último)

# Actualizar un elemento existente
frutas = ["manzana", "banana", "cereza"]
frutas[1] = "pera"

print(frutas) # ['manzana', 'pera', 'cereza']


numeros = [10, 20, 30,'cincuenta',True]

# 1. append(): agrega al final
numeros.append(40)
print(numeros) # [10, 20, 30, 40]

dias_semana = ('lunes','martes','miercoles','jueves','viernes','sabado','doming')

# dias_semana.append('juernes')
print(dias_semana)

numeros.insert(1, 15)
print(numeros) # [10, 15, 20, 30, 40]

colores = ["rojo", "verde", "azul", "amarillo", "verde"]
for i, color in enumerate(colores):
    print(f"el color{i} es: {color}")

print(colores)
# 1. remove() por valor
colores.remove("verde") # ['rojo', 'azul', 'amarillo']
print(colores)
# 2. pop() por índice (devuelve el valor)
eliminado = colores.pop(1) # Retorna 'azul'
print(colores)
# 3. del por índice directo
del colores[0] # ['amarillo']
print(colores)


# Declaración con llaves { clave: valor }
estudiante = {
    "nombre": "Diego",
    "edad": 28,
    "curso": "Full Stack",
    "activo": True,
    "pais":'BR'
}

print(estudiante["nombre"]) # "Diego"
# print(estudiante["pais"]) # "Diego"
print(estudiante.get("pais", "CO"))
# pais = estudiante.get("pais", "CO") # Retorna "CO" por defecto

for clave, valor in estudiante.items():
    print(f"{clave.capitalize()}: {valor}")


def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

# 📌 Ejemplo con lista desordenada
precios = [50, 20, 40, 10, 30]
resultado = bubble_sort(precios)
print(resultado)
# Salida: [10, 20, 30, 40, 50]


def insertion_sort(lista):
    for i in range(1, len(lista)):
        clave = lista[i]
        j = i - 1
        while j >= 0 and clave < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = clave
    return lista

# 📌 Ejemplo con lista desordenada
edades = [25, 18, 40, 12, 30]
resultado = insertion_sort(edades)
print(resultado)