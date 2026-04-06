#İlk hali:
# import cv2
# import numpy as np

# def para_say(resim_yolu= r'C:\\OpenCv\\test_images\\coins.png'):
#     image = cv2.imread(resim_yolu)
#     output = image.copy()
#     gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
#     gray = cv2.medianBlur(gray, 7)

#     circles = cv2.HoughCircles(
#         gray, 
#         cv2.HOUGH_GRADIENT, dp=1.6, minDist=120,
#         param1=140, param2=50, minRadius=50, maxRadius=170
#     )

#     toplam_tutar = 0

#     if circles is not None:
#         circles = np.uint16(np.around(circles))
        
#         for i in circles[0, :]:
#             merkez = (i[0], i[1]) # x, y
#             yaricap = i[2] # r
#             print(f"Tespit edilen daire yarıçapı: {yaricap}")

#             cv2.circle(output, merkez, yaricap, (0, 255, 0), 2)

#             # 85, 83 -> 1 TL
#             # 76 -> 50 Kr
#             # 64, 63 -> 25 Kr
#             # 58 -> 10 Kr
#             # 55, 54 -> 5 Kr
#             # 52 -> 1 Kr

#             if yaricap >= 80:
#                 toplam_tutar += 1.0
#                 print(f"Sayılan: 1 TL (r={yaricap})")
#             elif yaricap >= 70:
#                 toplam_tutar += 0.50
#                 print(f"Sayılan: 50 Kr (r={yaricap})")
#             elif yaricap >= 60:
#                 toplam_tutar += 0.25
#                 print(f"Sayılan: 25 Kr (r={yaricap})")
#             elif yaricap >= 57:
#                 toplam_tutar += 0.10
#                 print(f"Sayılan: 10 Kr (r={yaricap})")
#             elif yaricap >= 53:
#                 toplam_tutar += 0.05
#                 print(f"Sayılan: 5 Kr (r={yaricap})")
#             else:
#                 toplam_tutar += 0.01
#                 print(f"Sayılan: 1 Kr (r={yaricap})")

#         text = f"Toplam: {toplam_tutar:.2f} TL"
#         cv2.putText(output, text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)

#         cv2.imshow("Tespit Edilen Paralar", output)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()
#     else:
#         print("Para tespit edilemedi.")

# if __name__ == "__main__":
#     para_say()


#Düzenlenmiş hali-2:

# import cv2
# import numpy as np

# def para_say(resim_yolu= r'C:\\OpenCv\\test_images\\coins.png'):
#     # 1. Görüntüyü yükle
#     image = cv2.imread(resim_yolu)
#     if image is None:
#         print("Resim bulunamadı!")
#         return
        
#     output = image.copy()
#     gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#     # 2. Gürültüyü azalt
#     gray = cv2.medianBlur(gray, 7)

#     # 3. Daireleri tespit et
#     circles = cv2.HoughCircles(
#         gray, 
#         cv2.HOUGH_GRADIENT, dp=1.6, minDist=150,
#         param1=140, param2=40, minRadius=50, maxRadius=130
#     )

#     toplam_tutar = 0.0 # Float olarak başlattık

#     if circles is not None:
#         circles = np.uint16(np.around(circles))
        
#         for i in circles[0, :]:
#             merkez = (i[0], i[1])
#             yaricap = i[2]

#             # Parayı görsel üzerinde çiz
#             cv2.circle(output, merkez, yaricap, (0, 255, 0), 2)

#             # MANTIK KONTROLÜ (Girintilere dikkat!)
#             if yaricap >= 80:
#                 toplam_tutar += 1.0
#                 print(f"Sayılan: 1 TL (r={yaricap})")
#             elif yaricap >= 70:
#                 toplam_tutar += 0.50
#                 print(f"Sayılan: 50 Kr (r={yaricap})")
#             elif yaricap >= 60:
#                 toplam_tutar += 0.25
#                 print(f"Sayılan: 25 Kr (r={yaricap})")
#             elif yaricap >= 57:
#                 toplam_tutar += 0.10
#                 print(f"Sayılan: 10 Kr (r={yaricap})")
#             elif yaricap >= 53:
#                 toplam_tutar += 0.05
#                 print(f"Sayılan: 5 Kr (r={yaricap})")
#             else:
#                 toplam_tutar += 0.01
#                 print(f"Sayılan: 1 Kr (r={yaricap})")

#         # --- DİKKAT: BURASI DÖNGÜNÜN (for) DIŞINDA OLMALI ---
#         # Senin eski kodunda bu kısım yukarıdaki 'else' bloğunun içindeydi!
#         text = f"Toplam: {toplam_tutar:.2f} TL"
#         cv2.putText(output, text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)

#         cv2.imshow("Tespit Edilen Paralar", output)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()
#     else:
#         print("Para tespit edilemedi.")

# # FONKSİYONU ÇALIŞTIR
# if __name__ == "__main__":
#     para_say()



# Daireler doğru fakat toplam tutar yanlış yapay zekadan yardım alarak düzenledim.
#düzenlenmiş hali-3:
"""
import cv2
import numpy as np

def para_say(resim_yolu= r'C:\OpenCv\test_images\coins.png'):
    # 1. Görüntüyü yükle
    image = cv2.imread(resim_yolu)
    if image is None:
        print("Hata: Resim bulunamadı! Yolu kontrol et.")
        return
        
    output = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Hayaletleri (sahte daireleri) engellemek için arka planı yumuşatıyoruz
    # 11x11 GaussianBlur senin gri arka planın için en temizidir.
    gray = cv2.GaussianBlur(gray, (11, 11), 0)

    # 2. Daire Tespiti (HAYALET SAVAR & KÜÇÜK PARA YAKALAYICI)
    circles = cv2.HoughCircles(
        gray, 
        cv2.HOUGH_GRADIENT, 
        dp=1.2, 
        minDist=120,      # Paraların alt alta binmesini engeller
        param1=100, 
        param2=37,        # KRİTİK: 10 Kr ve 1 Kr için bu değer (37) tam sınırıdır
        minRadius=30,     # 1 Kuruşun (r=52) kaçmaması için 30 yaptık
        maxRadius=150
    )

    toplam_tutar = 0.0

    if circles is not None:
        circles = np.uint16(np.around(circles))
        
        # Paraları tek tek say ve türlerini belirle
        for i in circles[0, :]:
            merkez = (i[0], i[1])
            yaricap = i[2]

            # Parayı görsel üzerinde çiz (Yeşil halka)
            cv2.circle(output, merkez, yaricap, (0, 255, 0), 3)

            # SENİN TERMİNALDEKİ RAKAMLARINA GÖRE NOKTA ATIŞI HESAPLAMA
            if yaricap >= 80:
                print(f"Sayılan: 1 TL (r={yaricap})")    # 1 TL
            elif yaricap >= 70:
                print(f"Sayılan: 50 Kr (r={yaricap})")  # 50 Kr
            elif yaricap >= 60:
                print(f"Sayılan: 25 Kr (r={yaricap})")  # 25 Kr
            elif yaricap >= 57:
                print(f"Sayılan: 10 Kr (r={yaricap})")    # 10 Kr
            elif yaricap >= 53:
                print(f"Sayılan: 5 Kr (r={yaricap})")    # 5 Kr
            else:
                print(f"Sayılan: 1 Kr (r={yaricap})")    # 1 Kr

        # 3. Sonuçları ekrana bas
        final_text = f"Toplam: {toplam_tutar:.2f} TL"
        cv2.putText(output, final_text, (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 4)
        
        print(f"Sayılan Toplam Tutar: {final_text}")
        cv2.imshow("Hafiz Para Sayma - Son Nokta", output)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Para bulunamadı! param2 veya minRadius değerini kontrol et.")

if __name__ == "__main__":
    para_say()

"""



#Düzenlenmiş hali-4:

import cv2
import numpy as np

def para_say(resim_yolu= r'C:\OpenCv\test_images\coins.png'):
    image = cv2.imread(resim_yolu)
    output = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    circles = cv2.HoughCircles(
        gray, 
        cv2.HOUGH_GRADIENT, 
        dp=1.2,             
        minDist=140,      # Paraların birbirine binmesini engeller
        param1=90,         # Canny kenar algılama için eşik değeri 
        param2=50,        # KRİTİK: Boş yerdeki o koca daireyi bu değer (44) silecek!
        minRadius=30,     # Tüm paraların etrafını sarması için gerekli minimum yarıçap
        maxRadius=100     # Algılanan maksimum yarıçap  
    )
#             # 85, 83 -> 1 TL --> 80 ve üzeri sağladı.
#             # 76 -> 50 Kr   --> 75 ve 79 sağladı
#             # 64, 63 -> 25 Kr -->> 65 ve 66 sağladı
#             # 58 -> 10 Kr  --> 61 sağladı
#             # 55, 54 -> 5 Kr  --> 55 ve 58 sağladı
#             # 52 -> 1 Kr  --> 46 ve 48 sağladı

    toplam_tutar = 0.0

    if circles is not None:
        circles = np.uint16(np.around(circles))
        
        
        for i in circles[0, :]:
            merkez = (i[0], i[1])
            yaricap = i[2]
            cv2.circle(output, merkez, yaricap, (0, 255, 0), 3)

            if yaricap >= 80:
                cv2.putText(output, "1 TL", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 1.0
                print(f"Sayılan: 1 TL (r={yaricap})")
            elif yaricap >= 74:                                         
                cv2.putText(output, "50 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.50    # 50 Kr
                print(f"Sayılan: 50 Kr (r={yaricap})")
            elif yaricap >= 63:
                cv2.putText(output, "25 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.25    # 25 Kr
                print(f"Sayılan: 25 Kr (r={yaricap})")

            elif yaricap >= 59:
                cv2.putText(output, "10 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.10    # 10 Kr
                print(f"Sayılan: 10 Kr (r={yaricap})")

            elif yaricap >= 53:
                cv2.putText(output, "5 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.05    # 5 Kr
                print(f"Sayılan: 5 Kr (r={yaricap})")

            else:
                cv2.putText(output, "1 Kr", (merkez[0]-40, merkez[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
                toplam_tutar += 0.01    # 1 Kr
                print(f"Sayılan: 1 Kr (r={yaricap})")

        final_text = f"Toplam: {toplam_tutar:.2f} TL"
        print(f"--- Sayım Bitti: {final_text} ---")
        
        cv2.putText(output, final_text, (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 4)
        cv2.imshow("Hafiz Para Sayma - Final", output)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Para tespit edilemedi! param2 değerini kontrol et.")

if __name__ == "__main__":
    para_say()