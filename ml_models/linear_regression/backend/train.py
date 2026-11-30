import joblib
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Predecir precios de viviendas segun la superfice en m2

# Datos de entrenamiento X y Y
x = np.array([[70], [80], [90], [100], [110], [120], [130], [140], [150]])# Metros cuadrados de superficie

y = np.array([420000000, 800000000, 900000000, 15000000000, 18000000000, 21000000000, 24000000000, 27000000000, 3000000000]) #Precios en pesos colombianos

# Entrenar el modelo de regresion lineal
model = LinearRegression()
model.fit(x,y)

#Prediccion de prueba
#y_ped = model.predict(x)

# Imprimir los coeficientes del modelo
#print("Coeficiente de regresion: ", model.coef_)
#print("Termino independiente: ", model.intercept_)

# Graficar datos reales
#plt.scatter(x,y, color= 'red', label = 'Datos reales')

# # Graficar la linea de regresion
# plt.plot(x,y, color = 'blue', label = 'linea de regresion')


# # Mostrar la grafica
# plt.show()

# Guardar (Serializar) el modelo entrenado en un archivo
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model/linear_model.joblib"

joblib.dump(model, MODEL_PATH)