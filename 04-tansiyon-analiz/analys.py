import pandas as pd
from sklearn.cluster import KMeans # kumelemek için.
import numpy as np


def tansiyon_coz(tansiyon_str):
    try:
        sistolik,diyastolik= tansiyon_str.split("/")
        return int(sistolik), int(diyastolik)
    except Exception as hata:
        return np.nan, np.nan
    
def main():
    #excel verilerni al
    veri = pd.read_excel("tansiyon.xlsx") 
     
    veri[["sabah_sistolik","sabah_diyastolik"]] = veri["Sabah Tansiyon"].apply(lambda x : pd.Series(tansiyon_coz(x))) 
    
    veri[["aksam_sistolik","aksam_diyastolik"]] = veri["Akşam Tansiyon"].apply(lambda x : pd.Series(tansiyon_coz(x))) 

    # veri["Sabah Tansiyonu"].apply(...): Sütundaki her bir satırı tek tek alır ve içine yazdığın işlemi uygular.

    # tansiyon_coz(x): Daha önce tanımladığın bu özel fonksiyon, örneğin "120/80" metnini alıp büyük ve küçük tansiyon olarak iki değere (örneğin 120 ve 80) böler.

    # pd.Series(...): Fonksiyondan dönen bu iki değeri, Pandas'ın iki ayrı sütun olarak anlayabileceği bir yapıya dönüştürür.

    # veri[["sabah_sistolik", "sabah_diyostlik"]] = ...: Elde edilen bu iki sütunu, veri tablosuna yeni sütunlar olarak ekler.
    
    ozellikler = veri[["sabah_sistolik","sabah_diyastolik","aksam_sistolik","aksam_diyastolik" ]].dropna() # bos veriler varsa temizliyoz
    
    kmeans= KMeans(n_clusters=2, random_state=42)
    kumeler = kmeans.fit_predict(ozellikler)   
    ozellikler["cluster"] = kumeler # yukardaki egittimiz veriyi cluster ekliyoruz.
    
    kume_ortalamalari = ozellikler.groupby("cluster").mean()[["sabah_sistolik","aksam_sistolik"]]
    riskli_kume = kume_ortalamalari.mean(axis=1).idxmax() # maximum satırı olan kumeyi donduruyor sabahmı tansiyon daha yuksek yoksa aksammı oan goıre riskli ume diye bir degiskenin icinde atıyor
    
    ozellikler["risk"]= ozellikler["cluster"].apply(lambda x: "Risk" if x == riskli_kume else "Normal")
    
    #veriyi orjinal veriye göm
    veri = veri.join(ozellikler["risk"])
    
    risk_sayisi =veri["risk"].value_counts().get("Risk",0) # verini icindeki riski al , hic bulamazsan 0 dondur demek, direkt bize risk sayısını ve normal sayısını vermesini saglıyoruz.
    toplam= veri["risk"].count()
    genel_risk = "Yüksek Tansiyon Riski / Kalp Riski " if risk_sayisi/toplam >= 0.5 else "Normal Tansiyon"
    
    print("Günlük Risk Durumları")
    print(veri[["Tarih","risk"]])
    print("\nGenel Değerlendirme:", genel_risk)
    
    veri.to_excel("tansiyon_sonuc.xlsx", index=False)
    print("Sonuçlar 'tansiyon_sonuc.xlsx' dosyasına kaydedildi.")
    
if __name__ == "__main__":
    main()
        
        
    
        
        