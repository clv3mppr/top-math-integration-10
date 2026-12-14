from quadrature import *
from math import sin,pi,exp,log,sqrt
methods=[('mid',mid),('trap',trap),('simpson',simpson),('gauss2',gauss2)]
print('## Разминка x^2, n=10')
for name,f in [('left',left),('mid',mid),('trap',trap)]:
    v=f(lambda x:x*x,0,1,10);print(f'{name}: {v:.12f}; error={abs(v-1/3):.12g}')
assert abs(mid(lambda x:x*x,0,1,10)-.3325)<1e-12
assert abs(simpson(lambda x:x**3,0,1,2)-.25)<1e-14
print('\n## Сквозная таблица sin [0,pi]')
print('| method | n | value | error | previous/error | calls |')
print('|---|---|---|---|---|---|')
for name,method in methods:
    previous=None
    for n in [10,20,40,80]:
        value=method(sin,0,pi,n);error=abs(value-2);cost=2*n if name=='gauss2' else n+1 if name in ['trap','simpson'] else n
        print(f'|{name}|{n}|{value:.12f}|{error:.12g}|{previous/error if previous else 0:.5f}|{cost}|');previous=error
print('\n## Левые против трапеций')
for n in [10,20,40,80]:
    print(f'n={n}: sin left-trap={left(sin,0,pi,n)-trap(sin,0,pi,n):.12g}; x^2 left error={abs(left(lambda x:x*x,0,1,n)-1/3):.12g}')
print('Разность trap-left=(f(b)-f(a))*h/2. Для sin на [0,pi] концы нулевые — поправки нет. Это особенность этой задачи, не общий второй порядок левых прямоугольников.')
def minimum(method):
    hi=1
    while abs(method(sin,0,pi,hi)-2)>=1e-6: hi*=2
    lo=hi//2
    while lo+1<hi:
        m=(lo+hi)//2
        if abs(method(sin,0,pi,m)-2)<1e-6:hi=m
        else:lo=m
    return hi
nm,nt=minimum(mid),minimum(trap)
assert (nm,nt)==(907,1283)
print(f'Минимальные n: mid {nm}, trap {nt}. Цена: {nm} и {nt+1} вызовов, трапеции дороже в {(nt+1)/nm:.6f} раза.')
print('\n## Дуэль при равной цене')
for name,method,n,cost in [('mid',mid,20,20),('trap',trap,20,21),('simpson',simpson,20,21),('gauss2',gauss2,10,20),('gauss3',gauss3,6,18)]:
    v=method(sin,0,pi,n);print(f'{name}: calls={cost}, value={v:.12f}, error={abs(v-2):.12g}')
print('Лучший из четырёх основных: gauss2 (20 вызовов); из пяти дуэльных: gauss3 (18 вызовов).')
print('\n## Личные варианты: решены все пять, чтобы не предполагать номер в журнале')
variants=[(lambda x:x*exp(x),0,1,1),(lambda x:log(1+x),0,1,2*log(2)-1),(lambda x:1/(1+x),0,2,log(3)),(log,1,exp(1),1),(lambda x:4/(1+x*x),0,1,pi)]
for i,(f,a,b,exact) in enumerate(variants,1):
    errors=[]
    for name,method in methods:
        n=10 if name in ['mid','gauss2'] else 20
        value=method(f,a,b,n);error=abs(value-exact);errors.append((error,name));print(f'variant={i}, {name}, n={n}, value={value:.12f}, error={error:.12g}')
    print('Победитель:',min(errors)[1])
print('Примечание: у средних в личном заезде по условию только 10 вызовов, у остальных 20/21; фактическая цена указана через n и описание методов, сравнение не объявляется строго равным.')
print('\n## sqrt(x), n=32')
for name,method in methods:
    value=method(sqrt,0,1,32);print(f'{name}: {value:.12f}; error={abs(value-2/3):.12g}')
print('Излом производной в нуле нарушает гладкость, необходимую для высоких порядков: Симпсон проигрывает средним прямоугольникам; Gauss2 остаётся лучшим из этой четвёрки, но тратит 64 вызова.')
try:simpson(sin,0,pi,3)
except ValueError:print('Нечётное n в Simpson: ожидаемый отказ подтверждён.')
else:raise AssertionError('Odd Simpson n accepted')
