import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = pd.DataFrame({'Marks':[20, 40, 60, 80, 100]})

m = MinMaxScaler()
print("Min-Max Scaling:")
print(m.fit_transform(data))

s = StandardScaler()
print("Standardization:")
print(s.fit_transform(data))
