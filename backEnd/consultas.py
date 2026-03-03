from sqlalchemy import func
from main import session, Usuario, Gasto, Categoria

def obtener_gasto_por_categoria(usuario_id):
    # Realizamos un JOIN y una agregación (SUM)
    reporte = (
        session.query(
            Categoria.nombre,
            func.sum(Gasto.monto).label("total")
        )
        .join(Gasto, Categoria.id == Gasto.categoria_id)
        .filter(Gasto.usuario_id == usuario_id)
        .group_by(Categoria.nombre)
        .all()
    )

    # Convertimos a una lista de diccionarios (Formato ideal para JSON/React)
    datos_grafica = [{"x": nombre, "y": total} for nombre, total in reporte]
    
    return datos_grafica

# Prueba la función
if __name__ == "__main__":
    # Supongamos que tu usuario en DBeaver tiene el ID 1
    resultados = obtener_gasto_por_categoria(1)
    
    print("--- Reporte para la Gráfica ---")
    for dato in resultados:
        print(f"Categoría: {dato['x']} | Total: ${dato['y']}")