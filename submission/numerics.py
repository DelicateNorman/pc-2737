import mpmath as m
m.mp.dps=60
b=m.mpf(2)/9;M=m.mpf(11)/2
q=-m.expm1(-b*M)/b
J=lambda s: m.log(1+m.exp(s))-m.log(1-m.exp(s-M))-q/(1+m.exp(-s))
direct=m.exp(b*M)*m.quad(lambda s:m.exp(-b*s)*J(s),[0,M])
imparts=m.quad(lambda s:-m.exp(-b*s)*m.log((1+m.exp(M))/(1+m.exp(s)))+m.exp(b*s)*m.log(2/(1-m.exp(-s))),[0,M])
print("direct", direct,"parts",imparts)
assert abs(direct-imparts)<m.mpf('1e-48') and direct<-m.mpf(78079)/1047200
for kappa in [0,m.mpf(1)/4,m.mpf(2)/3]:
 # Fourier evaluation at pi/4, sum of angular terms.
 c=(kappa-m.mpf(3)/4)/4 + m.nsum(lambda k:(-1)**k/((2*k+1)*m.pi*(4-(2*k+1)**2)),[0,m.inf])
 print('cone',m.nstr(kappa,4),c)
 assert abs(c-(kappa/4-m.mpf(1)/16))<m.mpf('1e-48')
