from sklearn.ensemble import IsolationForest
import numpy as np

# Données normales (altitude, vitesse, vibration)
data_normale = np.array([[10,5,0.1],[12,6,0.15],[15,5.5,0.12],[11,5.8,0.11]])

detector = IsolationForest(contamination=0.1)
detector.fit(data_normale)

# Nouvelles données à tester
test_data = np.array([[14,5.5,0.13],[50,25,5.0]])

predictions = detector.predict(test_data)

for i, pred in enumerate(predictions):
    if pred == -1:
        print(f"⚠️ Anomalie détectée ligne {i} !")
    else:
        print(f"✅ Comportement normal ligne {i}")
