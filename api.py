from fastapi.responses import FileResponse
from fastapi import FastAPI
from pydantic import BaseModel, Field
from gastos import agregar_gasto, obtener_gastos, obtener_total, total_por_categoria

app = FastAPI()


class GastoNuevo(BaseModel):
    monto: float = Field(gt=0)
    categoria: str = Field(min_length=1)
    descripcion: str = ""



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


@app.post("/gastos")
def crear_gasto(gasto: GastoNuevo):
    agregar_gasto(gasto.monto, gasto.categoria, gasto.descripcion)
    return {"mensaje": "Gasto agregado"}

@app.get("/")
def inicio():
    return FileResponse("index.html")