import numpy as np
c=np.arange(1,10)
m1=c.reshape(3,3)
e=np.arange(20,29)
m2=e.reshape(3,3)

print(m1+m2)
print(m2-m1)
print(m1*m2)
print(m1@m2)


