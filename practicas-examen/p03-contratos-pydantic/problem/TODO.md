# TODO: Práctica 3 (contratos Pydantic)

## Preparación
- [ ] Añadir Pydantic como dependencia del proyecto: `uv add pydantic` (ahora no está en `pyproject.toml`)
- [ ] Entrenar el modelo: `uv run entrenar` (todavía no existe `models/modelo.joblib`)

## `src/reservas/schemas.py`
- [ ] TODO 1: `model_config = ConfigDict(extra="forbid")` para rechazar campos inventados
- [ ] TODO 2: los 8 campos con `Field(ge/gt/le)` y `canal: Literal["web", "agencia", "telefono"]`
- [ ] TODO 3: `@field_validator("canal", mode="before")` + `@classmethod` que haga `strip().lower()`
- [ ] TODO 4: `@model_validator(mode="after")`: si `adultos + ninos > MAX_HUESPEDES`, `ValueError` con "6 huespedes"; si no, devolver `self`
- [ ] TODO 5: `PrediccionSalida` con `probabilidad_cancelacion` (0-1) y `riesgo: Literal["bajo", "medio", "alto"]`
- [ ] Checkpoint: 41 tests en verde

## `src/reservas/inference.py`
- [ ] TODO 6: `predecir()` devuelve `PrediccionSalida` (cambiar también la anotación `-> dict`)
- [ ] Checkpoint: 43 tests en verde

## `src/reservas/predict.py`
- [ ] TODO 7: construir `ReservaEntrada`. Si salta `ValidationError`: stderr con "Error: datos de la reserva no validos" + `formatear_errores()`, nada en stdout y `return 2`. Si es válida: imprimir `model_dump_json()` y `return 0`
- [ ] Checkpoint: 46 tests en verde

## Comprobación final
- [ ] `uv run pytest`: 46 tests en verde
- [ ] `uv run predecir --input ejemplos/reserva.json` imprime el JSON de la predicción
- [ ] `uv run predecir --input ejemplos/reserva_invalida.json` muestra un error por campo, sin traza, y `echo $?` da 2
- [ ] Contestar las 6 preguntas de repaso (están en README_PERSONAL.md)

## Estado de los tests (29/11/2026)

**No se ha podido ejecutar `python3 -m pytest`:** el permiso para el comando
fue denegado en esta sesión. Para ejecutarlo: `uv run pytest` dentro de `problem/`.

Total: **46 tests** (27 en schemas, 9 en inference, 5 en cli, 3 en cargador y
2 en features).

Lo que debería salir según el código actual, sin ejecutarlo:

- **Sin Pydantic instalado** (estado actual del `pyproject.toml`): fallan todos,
  porque `schemas.py` importa `pydantic` y casi todos los módulos dependen de él.
- **Con Pydantic instalado y sin hacer los TODO: 15 en verde y 31 en rojo**, lo mismo que dice el enunciado.
  - Pasarían (15): `test_clasificar_riesgo` (6), `test_variables_en_el_orden_del_modelo`,
    los 3 de `test_cargador`, `test_cli_fichero_inexistente_devuelve_1`,
    `test_cli_json_roto_devuelve_1` y `test_los_limites_son_validos` (3). Estos 3
    últimos pasan "por casualidad": el modelo vacío lo acepta todo.
  - Fallarían (31): el resto de `test_schemas` (24), `test_preparar_fila_ordena_las_columnas`,
    3 de `test_inference` (`predecir` devuelve dict y además `preparar_fila` falla
    con un modelo vacío) y 3 de `test_cli` (`NotImplementedError` del TODO 7).
