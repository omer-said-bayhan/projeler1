import numpy as np
buyuk_matris =np.arange(16).reshape(4,4)
satir = buyuk_matris[1,:]
sutun = buyuk_matris[:,2]
kare = buyuk_matris[1:3,1:3]
print(buyuk_matris)
print(sutun)
print(satir)
print(kare)