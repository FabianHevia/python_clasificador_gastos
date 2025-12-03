'''

Clasifica transacciones según palabras clave.

'''

# Código

# Tenemos un diccionario con valores alineados según comida, transporte o hogar
reglas = {
    "comida": ["burger", "pizza", "cafe"],
    "transporte": ["uber", "bus", "metro"],
    "hogar": ["luz", "agua", "gas"]
}

# Vamos a tener las siguientes descripciones de transacciones
trans = ["uber 3500", "burger 5500", "luz 18000", "cafe 2000"]

# Creamos un diccionario de clasificados
clasificados = {k: [] for k in reglas}

for t in trans:

    for cat, kws in reglas.items():
        # Tomando cada elemento en la lista trans de la lista reglas

        if any(kw in t.lower() for kw in kws):
            '''
            
            Convertir la transacción a minúsculas, si alguna palabra clave 
            aparece en la descripción, añadir la transacción a esa categoría.

            '''
            clasificados[cat].append(t)
            # Evitamos clasificar la misma transacción en otras categorías
            break

print(clasificados)


'''

Este es un ejemplo simple que busca tomar una lista de descripciones de 
transacciones y asignarlas a categorías usando palabras clave. 
Si la descripción contiene alguna de las palabras clave asociadas a una 
categoría, la transacción se clasifica en esa categoría, esto es sumamente
útil para ir buscando y asignando listas en una base de datos desordenada.

'''