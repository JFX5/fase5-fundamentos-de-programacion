# Nombre del estudiante: Juan Felipe Arias
# Grupo: 2204
# Programa: Ingenieria Electronica

# ==== DECLARACION DE CONSTANTES ====
CAT_OBJETIVO = "Comidas"   
UMBRAL_PRECIO = 20000    
DESCUENTO = 0.15        


# ====== RECIBE LA CATEGORIA Y EL PRECIO BASE DE UN PRODUCTO ======
def precio_final(categoria, precio_base):

    # ==== 2 CONDICIONES (categoria, precio_base) DEBEN CUMPLIRSE PARA PROCESAR EL DESCEUNTO ====
    if categoria == CAT_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)

    # ==== SI NO SE CUMPLE MANTIENE EL PRECIO BASE =====
    return precio_base


#  ======= CADA FILA CONTIENE EL NOMBRE, CATEGORIA, PRECIO BASE EN COP ========
menu = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza Personal", "Comidas", 28000],
    ["Sandwich", "Comidas", 20000],
    ["Perro Caliente", "Comidas", 17000],
    ["Jarra de Limonada", "Bebidas", 24000],
    ["Brownie", "Postres", 9000],
]

print("PROMOCION DEL RESTAURANTE")

#  ===== RECORRE EL MENU, TOMA LOS 3 DATOS DE CADA PRODUCTO =========
for nombre, categoria, precio_base in menu:

    # ===== Calcula el precio final del producto actual ======
    total = precio_final(categoria, precio_base)

    #  ===== Muestra el nombre, el precio base y el precio final =====
    print("Producto:", nombre, "| Precio Base:", precio_base,
        "| Precio Final (COP):", round(total, 2))
