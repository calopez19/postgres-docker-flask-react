from flask import Flask, jsonify
from main import session, Gasto, Categoria
from sqlalchemy import func
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

@app.route('/api/reporte-gastos/<int:usuario_id>', methods=['GET'])
def reporte_gastos(usuario_id):
    reporte = (
        session.query(Categoria.nombre, func.sum(Gasto.monto).label("total"))
        .join(Gasto, Categoria.id == Gasto.categoria_id)
        .filter(Gasto.usuario_id == usuario_id)
        .group_by(Categoria.nombre)
        .all()
    )
    
    datos = [{"x": nombre, "y": total} for nombre, total in reporte]
    return jsonify(datos)

# Para correrlo: python nombre_archivo.py
if __name__ == '__main__':
    app.run(debug=True, port=5000)