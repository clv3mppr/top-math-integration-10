from bisect import bisect_left
def validate(xs,ys):
    if len(xs)!=len(ys) or len(xs)<2 or any(a>=b for a,b in zip(xs,xs[1:])):raise ValueError('strictly increasing nodes required')
def piece_index(xs,x):
    # В узле берём левый кусок; вне таблицы продолжаем крайний (экстраполяция).
    return min(len(xs)-2,max(0,bisect_left(xs,x)-1))
def linear(xs,ys,x):
    validate(xs,ys);i=piece_index(xs,x)
    return ys[i]+(ys[i+1]-ys[i])/(xs[i+1]-xs[i])*(x-xs[i])
def gauss(a,b):
    n=len(b);a=[list(row)+[v] for row,v in zip(a,b)]
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(a[i][k]))
        if abs(a[pivot][k])<1e-14:raise ValueError('singular')
        a[k],a[pivot]=a[pivot],a[k]
        for i in range(k+1,n):
            factor=a[i][k]/a[k][k]
            for j in range(k,n+1):a[i][j]-=factor*a[k][j]
    x=[0.]*n
    for i in range(n-1,-1,-1):x[i]=(a[i][n]-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x
def solve_m(xs,ys):
    validate(xs,ys);h=[b-a for a,b in zip(xs,xs[1:])];m=len(xs)-2
    a=[[0.]*m for _ in range(m)];r=[0.]*m
    for i in range(m):
        a[i][i]=2*(h[i]+h[i+1])
        if i:a[i][i-1]=h[i]
        if i<m-1:a[i][i+1]=h[i+1]
        r[i]=6*((ys[i+2]-ys[i+1])/h[i+1]-(ys[i+1]-ys[i])/h[i])
    return [0]+gauss(a,r)+[0]
def coefficients(xs,ys,M):
    return [(ys[i],(ys[i+1]-ys[i])/h-h*(2*M[i]+M[i+1])/6,M[i]/2,(M[i+1]-M[i])/(6*h)) for i,h in enumerate(b-a for a,b in zip(xs,xs[1:]))]
def on_piece(coef,t):
    a,b,c,d=coef
    return a+b*t+c*t*t+d*t*t*t,b+2*c*t+3*d*t*t,2*c+6*d*t
def cubic(xs,coeff,x):
    i=piece_index(xs,x);return on_piece(coeff[i],x-xs[i])[0]
def diagonal(xs,ys):
    d=list(ys)
    for k in range(len(xs)-1):
        for i in range(len(xs)-1,k,-1):d[i]=(d[i]-d[i-1])/(xs[i]-xs[i-k-1])
    return d
def newton(xs,d,x):
    p=0;w=1
    for xi,di in zip(xs,d):p+=di*w;w*=x-xi
    return p
