import pytest
from fastapi.testclient import TestClient

import main

cliente = TestClient(main.app)


@pytest.fixture(autouse=True)
def reiniciar_tareas():
    main.tareas.clear()
    main.siguiente_id = 1
    yield
    main.tareas.clear()
    main.siguiente_id = 1


def test_crear_y_listar():
    respuesta = cliente.post(
        "/tareas",
        json={"titulo": "Estudiar FastAPI"}
    )


    assert respuesta.status_code == 201

    tarea = respuesta.json()
    assert tarea["titulo"] == "Estudiar FastAPI"
    assert tarea["hecha"] is False


    lista = cliente.get("/tareas").json()
    assert tarea in lista

def test_crear_tarea_sin_titulo_devuelve_422():
    respuesta = cliente.post("/tareas", json={})

    assert respuesta.status_code == 422

def test_crear_tarea_con_titulo_de_tipo_invalido_devuelve_422():
    respuesta = cliente.post("/tareas", json={"titulo": 123})

    assert respuesta.status_code == 422

def test_obtener_tarea_con_identificador_no_numerico_devuelve_422():
    respuesta = cliente.get("/tareas/abc")

    assert respuesta.status_code == 422

def test_obtener_tarea_existente():
    creada = cliente.post("/tareas", json={"titulo": "Estudiar FastAPI"}).json()

    respuesta = cliente.get(f"/tareas/{creada['id']}")

    assert respuesta.status_code == 200
    assert respuesta.json() == creada

def test_obtener_tarea_inexistente():
    respuesta = cliente.get("/tareas/999")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Tarea no encontrada"

def test_actualizar_titulo_tarea():
    creada = cliente.post("/tareas", json={"titulo": "Título inicial"}).json()

    respuesta = cliente.put(
        f"/tareas/{creada['id']}",
        json={"titulo": "Título actualizado"},
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["titulo"] == "Título actualizado"
    assert respuesta.json()["id"] == creada["id"]

def test_marcar_tarea_completada():
    creada = cliente.post("/tareas", json={"titulo": "Estudiar FastAPI"}).json()

    respuesta = cliente.put(
        f"/tareas/{creada['id']}",
        json={"titulo": creada["titulo"], "hecha": True},
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["hecha"] is True

def test_put_reemplaza_tarea_y_hecha_vuelve_a_false_si_se_omite():
    creada = cliente.post("/tareas", json={"titulo": "Tarea inicial"}).json()
    cliente.put(
        f"/tareas/{creada['id']}",
        json={"titulo": creada["titulo"], "hecha": True},
    )

    respuesta = cliente.put(
        f"/tareas/{creada['id']}",
        json={"titulo": "Tarea reemplazada"},
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["titulo"] == "Tarea reemplazada"
    assert respuesta.json()["hecha"] is False

def test_actualizar_tarea_inexistente():
    respuesta = cliente.put(
        "/tareas/999",
        json={"titulo": "Tarea inexistente"},
    )

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Tarea no encontrada"

def test_eliminar_tarea_existente():
    creada = cliente.post("/tareas", json={"titulo": "Estudiar FastAPI"}).json()

    respuesta = cliente.delete(f"/tareas/{creada['id']}")

    assert respuesta.status_code == 204
    assert respuesta.content == b""
    assert all(
        tarea["id"] != creada["id"]
        for tarea in cliente.get("/tareas").json()
    )


def test_eliminar_tarea_inexistente():
    respuesta = cliente.delete("/tareas/999")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Tarea no encontrada"

def test_listar_todas_las_tareas_sin_filtro():
    pendiente = cliente.post("/tareas", json={"titulo": "Pendiente"}).json()
    completada = cliente.post("/tareas", json={"titulo": "Completada"}).json()
    cliente.put(
        f"/tareas/{completada['id']}",
        json={"titulo": completada["titulo"], "hecha": True},
    )

    respuesta = cliente.get("/tareas")

    assert respuesta.status_code == 200
    assert [tarea["hecha"] for tarea in respuesta.json()] == [False, True]

def test_listar_tareas_completadas():
    cliente.post("/tareas", json={"titulo": "Pendiente"})
    completada = cliente.post("/tareas", json={"titulo": "Completada"}).json()
    cliente.put(
        f"/tareas/{completada['id']}",
        json={"titulo": completada["titulo"], "hecha": True},
    )

    respuesta = cliente.get("/tareas?hecha=true")

    assert respuesta.status_code == 200
    assert [tarea["id"] for tarea in respuesta.json()] == [completada["id"]]
    assert respuesta.json()[0]["hecha"] is True

def test_listar_tareas_pendientes():
    completada = cliente.post("/tareas", json={"titulo": "Completada"}).json()
    pendiente = cliente.post("/tareas", json={"titulo": "Pendiente"}).json()
    cliente.put(
        f"/tareas/{completada['id']}",
        json={"titulo": completada["titulo"], "hecha": True},
    )

    respuesta = cliente.get("/tareas?hecha=false")

    assert respuesta.status_code == 200
    assert [tarea["id"] for tarea in respuesta.json()] == [pendiente["id"]]
    assert respuesta.json()[0]["hecha"] is False

def test_listar_tareas_sin_coincidencias():
    cliente.post("/tareas", json={"titulo": "Pendiente"})

    respuesta = cliente.get("/tareas?hecha=true")

    assert respuesta.status_code == 200
    assert respuesta.json() == []
