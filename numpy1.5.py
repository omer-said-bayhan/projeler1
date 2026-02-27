import numpy as np
tablo = np.random.randint(0,100 ,(3,4))

satir = tablo[0:2,:]
satir[satir>70]=70
print(tablo)
print(satir)
