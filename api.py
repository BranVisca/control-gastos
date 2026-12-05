from fastapi import FastAPI
from gastos import obtener_gastos, obtener_total, total_por_categoria

app = FastAPI()


@app.get("/gastos")
def listar_gastos():
    return [
        {"monto": monto, "categoria": categoria, "descripcion": descripcion}
        for monto, categoria, descripcion in obtener_gastos()
    ]


@app.get("/total")
def total():
    return {"total": obtener_total()}


@app.get("/total-por-categoria")
def por_categoria():
    return [
        {"categoria": categoria, "total": total}
        for categoria, total in total_por_categoria()
    ]