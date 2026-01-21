import numpy as np
from sklearn.linear_model import LinearRegression

# Données d'entraînement (temps, altitude, vitesse → batterie)
X_train = np.array([[0, 0, 0], [60, 10, 5], [120, 20, 8], [180, 15, 6]])
y_train = np.array([100, 90, 75, 60])

model = LinearRegression()
model.fit(X_train, y_train)

# Exemple de prédiction
temps_vol = 240
altitude = 25
vitesse = 7

prediction = model.predict([[temps_vol, altitude, vitesse]])
print(f"🔋 Batterie prédite après {temps_vol}s : {prediction[0]:.1f}%")
