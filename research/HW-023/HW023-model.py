"""HW-023. Python 3, stdlib. Coordinates on HW-007 PDF pages rendered at 1520px width (pdftoppm -scale-to 1520)."""
from math import dist,sqrt,log
# label,P3,P2. Manually picked centres. X01 excluded.
points=[('Q1',420,427,459,354),('Q2',415,604,459,499),('Q3',771,612,763,517),('R',286,335,351,266),('N1',532,713,544,587),('N2',630,718,623,591),('037',603,532,614,432),('038',684,522,678,417),('044',731,754,717,615),('039',815,810,781,670)]
def fit(data):
 x=[[a,b,1] for _,a,b,c,d in data]
 y=[[c,d] for _,a,b,c,d in data]
 m=[[sum(r[i]*s[j] for r,s in zip(x,[v+w for v,w in zip(x,y)])) for j in range(5)] for i in range(3)]
 for i in range(3):
  m[i]=[v/m[i][i] for v in m[i]]
  for k in range(3):
   if k!=i:m[k]=[a-m[k][i]*b for a,b in zip(m[k],m[i])]
 return lambda a,b:tuple(round(sum(r[j]*v for r,v in zip(m,[a,b,1])),3) for j in (3,4))
f=fit(points)
print('A,B,center',f(243,697),f(335,711),f(289,704))
print('X01 residual',dist(f(289,704),(365,577)), 'P2 pad spacing',dist(f(243,697),f(335,711)))
print('fit rms',sqrt(sum(dist(f(a,b),(c,d))**2 for _,a,b,c,d in points)/len(points)))
print('leave-one-out control RMS',sqrt(sum(dist(fit(points[:i]+points[i+1:])(a,b),(c,d))**2 for i,(_,a,b,c,d) in enumerate(points))/len(points)))
print('X01 leave-one-out', [fit(points[:i]+points[i+1:])(289,704) for i in range(len(points))])
print('X01 to N1',dist(f(289,704),(544,587)))
for e in [30,31,31.6]:
 a,b,c=(238+235-e)/2,(e+235-238)/2,(238+e-235)/2
 print('star',a,b,c,'delta FE FG EG',a+b+a*b/c,a+c+a*c/b,b+c+b*c/a)
for v in [1,1.2]:
 d=v/19
 print('Vout,D,P1,P2,dI',v,d,100*(.0037*(1-d)+.0086*d),100*(.0086*(1-d)+.0037*d),v*(1-d)/(.45e-6*500e3))
for r in [31,238,200000,1e7]:
 print(r,'time 100 to 90mV, s',[(uf,uf*1e-6*r*log(10/9)) for uf in [2.2,560]])
