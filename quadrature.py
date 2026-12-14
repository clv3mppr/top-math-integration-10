from math import sqrt
def check(n):
    if not isinstance(n,int) or n<1: raise ValueError('n must be a positive integer')
def left(f,a,b,n):
    check(n);h=(b-a)/n;return h*sum(f(a+i*h) for i in range(n))
def mid(f,a,b,n):
    check(n);h=(b-a)/n;return h*sum(f(a+(i+.5)*h) for i in range(n))
def trap(f,a,b,n):
    check(n);h=(b-a)/n;return h*((f(a)+f(b))/2+sum(f(a+i*h) for i in range(1,n)))
def simpson(f,a,b,n):
    check(n)
    if n%2: raise ValueError('n must be even')
    h=(b-a)/n;return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))
def gauss2(f,a,b,n):
    check(n);h=(b-a)/n;t=1/sqrt(3)
    # Узлы строго внутри каждого куска; значения f(a), f(b) не требуются.
    return h/2*sum(f(a+(i+.5)*h-h*t/2)+f(a+(i+.5)*h+h*t/2) for i in range(n))
def gauss3(f,a,b,n):
    check(n);h=(b-a)/n;t=sqrt(3/5)
    return h/2*sum(5/9*f(a+(i+.5)*h-h*t/2)+8/9*f(a+(i+.5)*h)+5/9*f(a+(i+.5)*h+h*t/2) for i in range(n))
