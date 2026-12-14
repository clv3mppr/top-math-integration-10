from math import sin
from splines import *
xs=[1,3,5];ys=[2,6,4];M=solve_m(xs,ys);c=coefficients(xs,ys,M);d=diagonal(xs,ys)
print('## Сквозной пример\nM:',M,'\nКоэффициенты a,b,c,d:',c)
assert M==[0,-2.25,0]
for i in range(2):print('Линейный кусок:',i,'наклон',(ys[i+1]-ys[i])/(xs[i+1]-xs[i]))
print('Стык слева:',on_piece(c[0],2),'справа:',on_piece(c[1],0))
assert on_piece(c[0],2)==on_piece(c[1],0)==(6,.5,-2.25)
for x,y in zip(xs,ys):assert abs(cubic(xs,c,x)-y)<1e-12
assert abs(cubic(xs,c,2)-4.5625)<1e-12
print('|x|linear|cubic|Newton|Newton-linear|zone|\n|---|---|---|---|---|---|')
for i in range(13):
    x=1+i*.5;l=linear(xs,ys,x);n=newton(xs,d,x)
    print(f'|{x:.1f}|{l:.6f}|{cubic(xs,c,x):.6f}|{n:.6f}|{n-l:.6f}|{"interpolation" if x<=5 else "extrapolation"}|')
print('Максимум |Newton-linear| внутри таблицы 0.75 при x=2 и x=4. За краем x=5.5,6,7 разности 0.9375,2.25,6. Истинная функция не задана — победителя по точности назвать нельзя.')
xs=[0,.5,1];ys=list(map(sin,xs));M=solve_m(xs,ys);c=coefficients(xs,ys,M);d=diagonal(xs,ys)
print('\n## Охота sin\nЗначения:',ys,'\nДиагональ:',d,'\nM:',M)
print('Наклоны:',[(ys[i+1]-ys[i])/.5 for i in range(2)])
print('|x|sin|linear error|cubic error|Newton error|\n|---|---|---|---|---|')
maxima=[(0,0)]*3
for i in range(9):
    x=1+i*.5;v=sin(x);errors=[abs(linear(xs,ys,x)-v),abs(cubic(xs,c,x)-v),abs(newton(xs,d,x)-v)]
    print(f'|{x:.1f}|{v:.8f}|'+''.join(f'{e:.8f}|' for e in errors))
    for j,e in enumerate(errors):
        if e>maxima[j][0]:maxima[j]=(e,x)
print('Максимумы (ошибка,точка) linear/cubic/Newton:',maxima)
assert [p[1] for p in maxima]==[5,5,4]
assert abs(maxima[2][0]-1.3056)<1e-4
print(f'Рекорд по минимальной максимальной ошибке: Newton, {maxima[2][0]:.8f}, точка 4.0. За таблицей гарантий нет: кубический кусок взлетает из-за ведущего кубического члена, не из-за ошибки склейки.')
xx=[0,.5,1,1.5];yy=list(map(sin,xx));dd=diagonal(xx,yy);newmax=[(0,0)]*2
print('\n## Четвёртый узел\n|x|linear old|linear new|Newton old|Newton new|\n|---|---|---|---|---|')
for i in range(6):
    x=1+i*.1;err=[abs(linear(xs,ys,x)-sin(x)),abs(linear(xx,yy,x)-sin(x)),abs(newton(xs,d,x)-sin(x)),abs(newton(xx,dd,x)-sin(x))]
    print(f'|{x:.1f}|'+''.join(f'{e:.8f}|' for e in err))
    for j,k in enumerate([1,3]):
        if err[k]>newmax[j][0]:newmax[j]=(err[k],x)
print('Новые максимумы linear/Newton:',newmax)
# Линейному сплайну добавлен один кусок, старые наклоны не изменены.
print('Новый наклон:',(yy[3]-yy[2])/.5,'; x=1.4 теперь внутри таблицы. Соседние куски ломаной не изменились; для кубического сплайна изменение границы в общем случае меняет и старые коэффициенты.')
