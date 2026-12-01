"""Contratos de entrada y salida del modelo (TU).

Las reglas de cada campo estan en la tabla del enunciado.
"""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

MAX_HUESPEDES = 6
Canal = Literal["web","agencia","telefono"]
riesgo = Literal["bajo","medio","alto"]
class ReservaEntrada(BaseModel):
    """Datos de una reserva que recibe el modelo."""

    # TODO 1: rechazar campos que no existan en el contrato. Investiga
    #   model_config = ConfigDict(...) y la opcion `extra`.
    #   Comprobacion: test_schemas.py::test_campo_inventado_se_rechaza

    model_config = ConfigDict(extra="forbid")

    # TODO 2: los 8 campos con su tipo y sus rangos usando Field(ge=, gt=, le=).
    #   `canal` solo admite "web", "agencia" o "telefono": usa Literal.
    #   Los nombres deben coincidir con VARIABLES (data/features.py).
    #   Comprobacion: test_schemas.py::test_valores_fuera_de_rango y test_los_limites_son_validos
    antelacion_dias : int = Field(ge = 0, le = 365)
    noches : int = Field(ge = 1 , le = 30)
    adultos : int = Field(ge = 1 , le =4)
    ninos : int = Field (ge = 0 ,le=4)
    precio_noche : float = Field (gt = 0 , le = 1000)
    canal : Canal 
    cancelaciones_previas : int = Field (ge = 0 , le = 10)
    peticiones_especiales : int = Field (ge = 0 , le = 5 )



    @field_validator("canal",mode="before")
    @classmethod 
    def valores_canal(cls,v):
        if isinstance(v,str):
            return v.strip().lower()
    #duda : se pondria como field validator ? 

    @model_validator(mode="after")
    def comprobar_huespedes(self):
        if (self.ninos + self.adultos) > MAX_HUESPEDES:
            raise ValueError(f"El número de adultos + niños no puede superar {MAX_HUESPEDES} huespedes")
        return self


class PrediccionSalida(BaseModel):
    """Respuesta del modelo."""

    probabilidad_cancelacion: float = Field(ge=0, le=1)
    riesgo: riesgo 
    # TODO 5: probabilidad_cancelacion (float entre 0 y 1) y riesgo
    #   ("bajo", "medio" o "alto"). Validar la salida protege a quien consume
    #   el modelo de un bug nuestro (por ejemplo, devolver 1.3 o "regular").
    #   Comprobacion: test_schemas.py::test_salida_*

