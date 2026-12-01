# tespit= finding
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np 
from statsmodels.tsa.arima.model import ARIMA
import warnings

warnings.filterwarnings("ignore") #sistemde ufak tekdek hatalar varsa bana gosterme demek bu.
data = {
    "Ay":["Ocak","Subat","Nisan","Mayıs","Haziran"],
    "Satış":[120,135,145,110,140]
}

df= pd.DataFrame(data)
df["Tarih"] = pd.date_range(start="2023-01-01", periods=len(df), freq="MS") # 6 ileriye gitsin bu tarihden itibare ferq = Ms TARİHİ BAŞLAT DEMEK

df.set_index("Tarih",inplace=True)

model = ARIMA(df["Satış"], order = (1,1,0)) # 1 ay gecikmeye al , 1defa değişim al , 0 hataları gormezden gel
model_fit = model.fit()

tahmin= model_fit.forecast(steps=6) #forecast = tahmin demek , 6 aylık tahmin olustur demek. steps=6 ileriyi gor dedik
future_dates= pd.date_range("2023-07-01", periods=6, freq="MS") # 6 AY İLERİSİNİ ALIYORUZ YİNE

#Grafik Alanı

plt.figure(figsize=(10,5))
plt.plot(df.index, df["Satış"], label = "Geçiş Satış",marker= "o") #goruntude yuvarlark gozuksun demek , marker= isaretler ,
plt.plot(future_dates, tahmin, label="Gelecek Tahmini" , marker = "x", linestyle="--")
plt.title("Emirhan İle Satış Tahmini")
plt.xlabel("Tarih")
plt.ylabel("Satış") #tight = sıkı
plt.legend() #Grafikteki çizgi veya renklerin hangi veriye ait olduğunu gösteren açıklama kutusunu ekler.
plt.grid(True)
plt.tight_layout()
plt.show()