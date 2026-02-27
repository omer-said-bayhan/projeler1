import numpy as np
dizi = np.array([1,2,3,4,5])# normal bir python dizisi yerine numpy dizisine dönusturur
matris = np.zeros((3,3))# 3 sait 3 sutun olan birtablo yapar
rastgele = np.random.rand(2,2)# rastgele 2*2 boyutunda 0-1 arasında sayılar üretir
sonuc =dizi*2
yeni_matris = np.arange(12).reshape(3,4)
print(yeni_matris)
print (rastgele)
print (sonuc)
print(yeni_matris.sum())
print(yeni_matris.max())
print(yeni_matris.mean())#ortalma
print(yeni_matris.all())# tüm elemanlar 0 dan farklımı diye bakar farklıysa true degilse false
print(yeni_matris.argmax())# en büyük degerin hangi sırasda oldugunu söyler
print(yeni_matris.min())# en kucugu
print(yeni_matris.any())#hic dolu deger varmı

