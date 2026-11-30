"""Inferencia: de un diccionario de datos a una prediccion (TU)."""
from reservas.data.features import preparar_fila
from reservas.model.cargador import cargar_modelo
from reservas.config import RUTA_MODELO
UMBRAL_MEDIO = 0.3
UMBRAL_ALTO = 0.6


def clasificar_riesgo(probabilidad: float) -> str:
    """Devuelve "bajo" si p < 0.3, "medio" si p < 0.6 y "alto" en el resto."""
    # TODO: usa las constantes UMBRAL_MEDIO y UMBRAL_ALTO (no escribas los
    #   numeros a mano). Fijate en los limites: 0.3 ya es "medio".
    #   Comprobacion: tests/test_inference.py::test_clasificar_riesgo
    if probabilidad < UMBRAL_MEDIO: 
        return "bajo"
    elif probabilidad < UMBRAL_ALTO: 
        return "medio"
    else: 
        return "alto"
    
    
def predecir(datos: dict) -> dict:
    """Devuelve {"probabilidad_cancelacion": float, "riesgo": str}."""
    # TODO: prepara la fila, carga el modelo y calcula la probabilidad de la
    #   clase 1 (cancelada) con predict_proba(fila)[0][1]. Conviertela a float
    #   de Python, redondea a 4 decimales y anade el riesgo.
    #   Comprobacion: tests/test_inference.py::test_predecir_*
    datos_preparados = preparar_fila(datos)
    modelo_cargado = cargar_modelo(RUTA_MODELO) #me devuelve el modelo 

    #el modelo es el que tiene el metodo predict proba. modelo_cargado es un pipeline por tanto tiene ya el metodo  

    probabilidad_cancelacion = modelo_cargado.predict_proba(datos_preparados)[0, 1] #fila 0 columna 1 porque es una tabla con todos los datos que yo le pase 
    riesgo = clasificar_riesgo(probabilidad_cancelacion)

    return {"probabilidad_cancelacion":float(round(probabilidad_cancelacion,4)) , "riesgo" : riesgo}
    #modelo cargado tiene un metodo de joblib que es predict_proba
    
