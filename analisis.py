import pandas as pd

# Creamos unos datos de ventas ficticios para probar
datos = {
    'Producto': ['Laptop', 'Mouse', 'Monitor'],
    'Precio': [800000, 25000, 150000],
    'Cantidad': [2, 10, 5]
}

df = pd.DataFrame(datos)

# Cálculo básico de subtotal
df['Subtotal'] = df['Precio'] * df['Cantidad']

print("--- Reporte de Ventas Megamedia ---")
print(df)