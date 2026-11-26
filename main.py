from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de tareas")


class TareaNueva(BaseModel):
    titulo: str
    hecha: bool = False
    fecha_limite: date | None = None


class Tarea(TareaNueva):
    id: int


tareas: dict[int, Tarea] = {}
siguiente_id = 1


@app.get("/tareas")
def listar(
    hecha: bool | None = None,
    vencida: bool | None = None,
) -> list[Tarea]:
    resultado = list(tareas.values())
    if hecha is not None:
        resultado = [tarea for tarea in resultado if tarea.hecha == hecha]
    if vencida is not None:
        hoy = date.today()
        resultado = [
            tarea
            for tarea in resultado
            if (
                tarea.fecha_limite is not None
                and tarea.fecha_limite < hoy
                and not tarea.hecha
            )
            == vencida
        ]
    return resultado


@app.get("/tareas/{id}")
def obtener_tarea(id: int) -> Tarea:
    if id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tareas[id]


@app.put("/tareas/{id}")
def actualizar_tarea(id: int, datos: TareaNueva) -> Tarea:
    if id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    tarea = Tarea(id=id, **datos.model_dump())
    tareas[id] = tarea
    return tarea


@app.delete("/tareas/{id}", status_code=204)
def eliminar_tarea(id: int) -> None:
    if id not in tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    del tareas[id]


@app.post("/tareas", status_code=201)
def crear(datos: TareaNueva) -> Tarea:
    global siguiente_id
    tarea = Tarea(id=siguiente_id, **datos.model_dump())
    tareas[tarea.id] = tarea
    siguiente_id += 1
    return tarea
