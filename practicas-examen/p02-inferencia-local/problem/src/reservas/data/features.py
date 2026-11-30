"""Variables del modelo y preparacion de la entrada (TU)."""
import pandas as pd

NUMERICAS = [
    "antelacion_dias",
    "noches",
    "adultos",
    "ninos",
    "precio_noche",
    "cancelaciones_previas",
    "peticiones_especiales",
]
CATEGORICAS = ["canal"]
# Orden exacto de columnas con el que se entreno el modelo (HECHO, lo usa train.py)
VARIABLES = NUMERICAS + CATEGORICAS


def validar_campos(datos: dict) -> None:
    """Lanza ValueError si faltan variables o sobran campos."""
    # TODO: calcula que variables de VARIABLES no estan en `datos` y que claves
    #   de `datos` no estan en VARIABLES. Si hay alguna, lanza ValueError con un
    #   mensaje que incluya sus nombres (el usuario tiene que saber que corregir).
    #   Comprobacion: tests/test_features.py::test_validar_campos_*
   
    dict_keys = datos.keys()
    faltan = [v for v in VARIABLES if v not in dict_keys]
    sobran = [s for s in dict_keys if s not in VARIABLES]

    if faltan or sobran: 
        errores_a_corregir = []
        if faltan : 
            errores_a_corregir.append(f"lo que te falta es esta variable: {faltan}")
        if sobran : 
            errores_a_corregir.append(f"lo que te sobra es esta variable: {sobran}")
        raise ValueError("y ".join(errores_a_corregir))

 

def preparar_fila(datos: dict) -> pd.DataFrame:
    """Devuelve un DataFrame de una fila con las columnas en el orden de VARIABLES."""
    # TODO: valida los campos y construye un pd.DataFrame de UNA fila con
    #   columns=VARIABLES. El modelo se entreno con ese orden: un diccionario
    #   puede llegar desordenado y no debe importar.
    #   Comprobacion: tests/test_features.py::test_preparar_fila_*

    #primer paso: coger solo una fila. => me he dado cuenta de que datos ya es una sola fila  
    validar_campos(datos) #esta función no devuelve nada, solo dice si hay error, si no hay pasa a la siguientye línea  
    #dict_ordenado_como_yo_quiero = {k: datos[k] for k in VARIABLES if k in datos} #no hace falta porque el orden ya lo pone el columns = VARIABLE 
    return pd.DataFrame([datos],columns=VARIABLES)