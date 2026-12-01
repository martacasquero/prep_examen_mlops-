# README personal: Práctica 3. Contratos de entrada y salida con Pydantic

Resumen de `README.md` y `ENUNCIADO_ALUMNOS.md`.

## De qué va

Es un modelo que predice el **riesgo de que se cancele una reserva de hotel**
(regresión logística de scikit-learn). Es el repaso de la **semana 4** y dura
unos 60-75 minutos.

En la práctica 2, `validar_campos()` solo comprobaba **qué campos llegaban**,
no si sus valores tenían sentido. El modelo aceptaba `"adultos": -3`,
`"canal": "email"` o 9 personas en una habitación y devolvía una probabilidad
que parecía buena pero no significaba nada.

Ahora el objetivo es escribir el **contrato** con Pydantic:

```
JSON -> ReservaEntrada -> preparar_fila() -> modelo -> PrediccionSalida -> JSON
        (tipos, rangos y reglas)                       (valida la salida)
```

Si los datos no cumplen el contrato, **el modelo no llega a ejecutarse** y el
usuario recibe un mensaje que dice qué campo tiene que corregir. Este mismo
contrato se reutilizará tal cual en la API FastAPI de la práctica 6.

## Estructura del proyecto

| Fichero | Qué hace | Estado |
|---|---|---|
| `src/reservas/config.py` | Rutas (datos, modelo) y semilla 42. `MODEL_PATH` se puede cambiar con una variable de entorno | HECHO |
| `src/reservas/schemas.py` | Contratos Pydantic `ReservaEntrada` y `PrediccionSalida` | **TÚ** |
| `src/reservas/train.py` | Entrenamiento (`uv run entrenar`) y guardado en `models/modelo.joblib` | HECHO |
| `src/reservas/data/features.py` | Lista de variables y `preparar_fila()` (ya sin `validar_campos()`) | HECHO |
| `src/reservas/model/cargador.py` | Carga el joblib una sola vez (`lru_cache`) | HECHO |
| `src/reservas/inference.py` | `predecir()` tiene que devolver `PrediccionSalida` | **TÚ** |
| `src/reservas/predict.py` | CLI con errores de validación legibles | **TÚ** |
| `ejemplos/` | `reserva.json` (válida) y `reserva_invalida.json` | — |
| `tests/` | Tests con pytest | HECHO, no se tocan |

## Comandos

```bash
uv add pydantic                                   # dependencia del proyecto, no de dev
uv run entrenar                                   # entrena y guarda el modelo
uv run predecir --input ejemplos/reserva.json     # predicción
uv run predecir --input ejemplos/reserva_invalida.json
echo $?                                           # debe ser 2
uv run pytest
```

## El contrato

### Entrada: `ReservaEntrada`

| Campo | Tipo | Regla |
|---|---|---|
| `antelacion_dias` | int | de 0 a 365 |
| `noches` | int | de 1 a 30 |
| `adultos` | int | de 1 a 4 |
| `ninos` | int | de 0 a 4 |
| `precio_noche` | float | mayor que 0 y como máximo 1000 |
| `canal` | str | solo `web`, `agencia` o `telefono`. Se normaliza antes de comprobarlo: `" Web "` pasa a `"web"` |
| `cancelaciones_previas` | int | de 0 a 10 |
| `peticiones_especiales` | int | de 0 a 5 |

Además:
- **No se admiten campos que no estén en la tabla.** `"mascota": "perro"` es un error, no se ignora.
- **Regla entre campos:** `adultos + ninos` no puede pasar de 6 (`MAX_HUESPEDES`).
  El mensaje de error tiene que incluir "6 huespedes".

### Salida: `PrediccionSalida`

| Campo | Tipo | Regla |
|---|---|---|
| `probabilidad_cancelacion` | float | entre 0 y 1 |
| `riesgo` | str | `bajo` (p < 0.3), `medio` (p < 0.6) o `alto` |

## Pasos y checkpoints

0. **Añadir Pydantic** con `uv add pydantic`. Al hacerlo, el enunciado dice que
   quedan **15 tests en verde y 31 en rojo**.
1. **`schemas.py`**:
   - TODO 1: rechazar campos que sobran con `model_config = ConfigDict(extra="forbid")`.
   - TODO 2: los 8 campos con `Field(ge=, gt=, le=)` y `Literal[...]` para `canal`.
   - TODO 3: `@field_validator("canal", mode="before")` + `@classmethod` que haga `strip().lower()` si es str.
   - TODO 4: `@model_validator(mode="after")` que compruebe la capacidad y devuelva `self`.
   - TODO 5: contrato de salida con `Field` y `Literal`.
   - **Checkpoint:** 41 tests en verde.
2. **`inference.py`** (TODO 6): `predecir()` devuelve `PrediccionSalida` en lugar de `dict`.
   **Checkpoint:** 43 en verde.
3. **`predict.py`** (TODO 7): construir `ReservaEntrada`. Si salta `ValidationError`,
   escribir en stderr "Error: datos de la reserva no validos" y
   `formatear_errores(error)`, sin imprimir nada en stdout, y devolver **2**. Si
   es válida, imprimir `predecir(...).model_dump_json()` y devolver 0.
   Códigos de salida: 0 correcto, 1 fichero no legible, 2 datos inválidos.
   **Checkpoint:** 46 en verde.

## Entrega

`uv run pytest` con los **46 tests en verde** y los dos ejemplos del CLI
funcionando: `reserva.json` imprime el JSON de la predicción y
`reserva_invalida.json` muestra un error por cada campo incorrecto, sin traza
de Python, y sale con código 2.

## Preguntas de repaso (examen)

1. ¿Por qué el validador de `canal` tiene que ser `mode="before"`? ¿Qué pasaría con `" Web "` si fuera `"after"`?
   *Pista: en `after` el `Literal` ya habría rechazado `" Web "` antes de llegar a normalizarlo.*
2. ¿Por qué la capacidad es un `model_validator` y no un `field_validator` sobre `ninos`?
   *Pista: es una regla entre dos campos, y un `field_validator` solo ve su propio campo.*
3. En `reserva_invalida.json` hay 4 adultos y 4 niños, pero el error de capacidad no aparece. ¿Por qué?
   *Pista: si algún campo ya ha fallado, el validador `after` del modelo no llega a ejecutarse.*
4. `ReservaEntrada(**{..., "noches": "3"})`, ¿falla? Investiga `strict=True`.
   *Pista: en modo lax Pydantic convierte "3" en 3; en modo estricto fallaría.*
5. ¿Qué ganas validando la **salida** si la genera tu propio código?
   *Pista: proteges a quien consume el modelo de tus propios bugs, como devolver 1.3 o "regular".*
6. Diferencia entre `model_dump()` (devuelve un dict de Python) y `model_dump_json()` (devuelve un str JSON).
