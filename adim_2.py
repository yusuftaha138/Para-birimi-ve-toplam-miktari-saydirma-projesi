
import cv2
import numpy as np
import time  

def gorsel_birlestir_ve_say_zamanli():
    resim_yolu = r'C:\OpenCv\test_images\coins.png'
    image = cv2.imread(resim_yolu)
    
    if image is None:
        print("Hata: Kaynak resim bulunamadı!")
        return
    print("\n--- Para Birleştirme ve Zaman Ölçüm Sistemi ---")
    try:
        satir = int(input("Kaç satır olsun?  "))
        sutun = int(input("Kaç sütun olsun?  "))
    except ValueError:
        print("Lütfen sayısal bir değer gir kankzi!")
        return

    start_time = time.time()

    yatay_seri = [image] * sutun
    yatay_blok = cv2.hconcat(yatay_seri)
    
    dikey_seri = [yatay_blok] * satir
    full_image = cv2.vconcat(dikey_seri)
    
    output = full_image.copy()
    gray = cv2.cvtColor(full_image, cv2.COLOR_BGR2GRAY)
    
    gray = cv2.GaussianBlur(gray, (11, 11), 0)
    circles = cv2.HoughCircles(
        gray, 
        cv2.HOUGH_GRADIENT, 
        dp=1.2,             
        minDist=140,      
        param1=90,         
        param2=50,        
        minRadius=30,     
        maxRadius=100     
    )

    toplam_tutar = 0.0

    if circles is not None:
        circles = np.uint16(np.around(circles))
        para_adedi = len(circles[0, :])

        for i in circles[0, :]:
            merkez = (i[0], i[1])
            yaricap = i[2]
            cv2.circle(output, merkez, yaricap, (0, 255, 0), 3)

            if yaricap >= 80:
                cv2.putText(output, "1 TL", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 1.0
            elif yaricap >= 74:
                cv2.putText(output, "50 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.50
            elif yaricap >= 63:
                cv2.putText(output, "25 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.25
            elif yaricap >= 59:
                cv2.putText(output, "10 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.10
            elif yaricap >= 53:
                cv2.putText(output, "5 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.05
            else:
                cv2.putText(output, "1 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.01


        end_time = time.time()
        gecen_sure = end_time - start_time

        final_text = f"Toplam: {toplam_tutar:.2f} TL"
        sure_text = f"Islem Suresi: {gecen_sure:.4f} saniye"
        adet_text = f"Tespit Edilen: {para_adedi} adet"

        print(f"\n{'-'*30}")
        print(f"ADET: {para_adedi}")
        print(f"SURE: {gecen_sure:.4f} sn")
        print(f"TUTAR: {final_text}")
        print(f"{'-'*30}")

        cv2.putText(output, final_text, (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 3, (255, 0, 0), 8)
        cv2.putText(output, sure_text, (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5)
        cv2.putText(output, adet_text, (50, 280), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)

        scale = 0.15 # %15 boyutuna indir
        width = int(output.shape[1] * scale)
        height = int(output.shape[0] * scale)
        resized = cv2.resize(output, (width, height), interpolation=cv2.INTER_AREA)

        cv2.imshow("Para Tarlasi Analizi", resized)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Hay aksi! Para bulunamadı.")

if __name__ == "__main__":
    gorsel_birlestir_ve_say_zamanli()