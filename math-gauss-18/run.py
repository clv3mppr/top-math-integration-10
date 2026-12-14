from math import sin,pi,exp,sqrt
from quadrature import mid,trap,simpson,gauss2
class Counter:
    def __init__(self,f):self.f=f;self.count=0
    def __call__(self,x):self.count+=1;return self.f(x)
def measure(method,f,a,b,n,exact):
    c=Counter(f);v=method(c,a,b,n)
    expected=n if method==mid else (2*n if method==gauss2 else n+1)
    assert c.count==expected,(method.__name__,c.count,expected)
    print(f'|{method.__name__}|{n}|{v:.12f}|{abs(v-exact):.9e}|{c.count}|')
    return abs(v-exact)
print('## x² на [0,1]')
print('|method|n|value|error|calls|\n|---|---|---|---|---|')
for m in [mid,trap,simpson,gauss2]:measure(m,lambda x:x*x,0,1,10,1/3)
# Гаусс-2 интегрирует степень до 3 точно, трапеции — лишь до 1.
assert abs(gauss2(lambda x:x*x,0,1,1)-1/3)<1e-12
measure(gauss2,lambda x:x*x,0,1,1,1/3)
print('\n## exp на [0,2]')
eg=measure(gauss2,exp,0,2,1,exp(2)-1)
et=measure(trap,exp,0,2,2,exp(2)-1)
measure(simpson,exp,0,2,2,exp(2)-1)
# Одиночный Гаусс: 2 вызова против 3 у трапеций n=2; не 4 против 3, как в одной фразе условия.
print(f'Гаусс использует 2 вызова против 3; ошибка меньше в {et/eg:.6f} раза.')
assert abs(gauss2(exp,0,2,1)-6.36810821)<1e-8
print('\n## Сходимость sin')
print('|m|value|error|previous/error|\n|---|---|---|---|');prev=None
for n in [1,2,4,8,16]:
    v=gauss2(sin,0,pi,n);e=abs(v-2)
    print(f'|{n}|{v:.12f}|{e:.9e}|{prev/e if prev else 0:.6f}|');prev=e
print('\n## Дуэль sin: 20–21 вызов')
print('|method|n|value|error|calls|\n|---|---|---|---|')
errors=[measure(m,sin,0,pi,n,2) for m,n in [(mid,20),(trap,20),(simpson,20),(gauss2,10)]]
print(f'При 20–21 вызове победил Гаусс-2×10: ошибка {errors[-1]:.9e}; трапеции хуже в {errors[1]/errors[-1]:.3f} раза.')
print('\n## sqrt: 32 куска (цена различается)')
print('|method|n|value|error|calls|\n|---|---|---|---|')
rough={m.__name__:measure(m,sqrt,0,1,32,2/3) for m in [mid,trap,simpson,gauss2]}
smooth=abs(trap(sin,0,pi,32)-2)/abs(gauss2(sin,0,pi,32)-2)
print(f'Отрыв Гаусса от трапеций: sqrt — {rough["trap"]/rough["gauss2"]:.3f}, sin — {smooth:.3f}. Бесконечная производная sqrt у нуля нарушает предпосылки гладкого случая, поэтому умные узлы помогают слабее.')
# Без точного ответа печатаем разность сгущений; это индикатор, не гарантированная граница ошибки.
for func,a,b,exact in [(sqrt,0,1,2/3),(sin,0,pi,2)]:
    s32=gauss2(func,a,b,32);s64=gauss2(func,a,b,64)
    print(f'{func.__name__}: S32={s32:.12f}; S64={s64:.12f}; difference={abs(s64-s32):.9e}; actual error32={abs(s32-exact):.9e}')
