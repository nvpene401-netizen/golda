#1
'''
x, y=input().split()
s=(int(x), int(y))
print(f'point {s}')
print(f'first {s[0]}')
print(f'last {s[1]}')
print(f'reversed {s[::-1]}')

#2
x, y, dx, dy=input().split()
orig=(int(x), int(y))
mo=(int(x)+int(dx), int(y)+int(dy))
print(f'original {orig}')
print(f'move {mo}')

#3
n=int(input())
a=[]
s=tuple()
for i in range(n):
    name, score=input().split()
    s=s+((name, int(score)),)
for i in s:
    if i[1]>=60:
        a.append(i[0])
print(a)

#4
n=int(input())
m=0
mt=tuple()
for i in range(n):
    name, score=input().split()
    tup=(name, int(score))
    if tup[1]>m:
        mt=tup
        m=tup[1]
print(*mt)

#5
s=input().split()
ss=set(s)
print(f'visits: {len(s)}')
print(f'people {len(ss)}')
print(f'extra visits {len(s)-len(ss)}')
print(f'names {sorted(ss)}')

#6
s=set(input().split())
s.add(input())
s.update(input().split())
s.discard(input())
s.remove(input())
print(sorted(s))

#7
a=set(input().split())
b=set(input().split())
print(sorted(a|b))
print(sorted(a&b))
print(sorted(a-b))
print(sorted(b-a))
print(sorted(a^b))

#8
req=set(input().strip().split())
skills=set(i.lower() for i in input().strip().split())
print(f'ready {req<=skills}')
print(f'missing {req-skills}')
print(f'extra {skills-req}')

#9
a=(input().split())
res=[]
for i in a:
    if i not in res:
        res.append(i)
if sorted(res)==sorted(set(a)):
    print(True)
print(f'uniqe {res}')
print(f'original {a}')

#10
n=int(input())
s=[]
for i in range(n):
    z=input().split()
    tup=(int(z[0]), int(z[1]))
    s.append(tup)
uniq=set(s)
overbook=[]
for i in uniq:
    if s.count(i)>1:
        overbook.append(i)
print(f'unique {uniq}')
print(f'overbook {sorted(overbook)}')
print(f'amount of overbook {len(overbook)}')

#11
reg=set(input().split())
n=int(input())
a=[]
for i in range(n):
    th, name=input().split()
    a.append((th.lower(), name.lower()))
py=set(a[i][1] for i in range(n) if a[i][0]=='python')
data=set(a[i][1] for i in range(n) if a[i][0]=='data')
print(f'attended: {sorted(py|data)}')
print(f'both {sorted(py&data)}')
print(f'exactly one {py^data}')
print(f'absent registred {reg-py|data}')
print(f'unexpected {py|data-reg}')
print(f'unique visitors {len(py|data)}')

#12
n=int(input())
s=input().split()
co=int(input())
tup=tuple(int(i) for i in s)
print(f'ends: {tup[0], tup[-1]}')
print(f'middle {tup[1:-1]}')
print(f'count {tup.count(co)}')
print(f'first index {tup.index(co)}')
print(f'original {tup}')

#13
n=int(input())
ma=[]
m=0
tg=()
for i in range(n):
    name, sc=input().split()
    tg=tg+((name, int(sc)),)
    if int(sc)>m:
        m=int(sc)
for i in tg:
    if i[-1]==m:
        ma.append(i[0])
print(m)
print(ma)

#14
names=set(input().split())
n=int(input())
for i in range(n):
    a=input().split()
    if a[0]=='ADD':
        names.add(a[1])
    elif a[0]=='DISCARD':
        names.discard(a[1])
    elif a[0]=='HAS':
        print(f'{a[0]} {a[1]}: {a[1] in names}')
    elif a[0]=='REMOVE':
        names.remove(a[1])
print(f'final {sorted(names)}')

#15
a=input().lower().split()
b=input().lower().split()
c=(set(a)&set(b))
d=len(set(a)|set(b))
print(f'common {sorted(c)}')
if len(a)+len(b)!=0:
    print(f'overlap {(100*len(c))/d:.1f}%')
else:
    print('overlap 100.0%')

#16
a=set(input().split())
b=set(input().split())
c=set(input().split())
print(f'all three: {sorted(a&b&c)}')
print(f'only a: {sorted(a-b-c)}')

#17
n=int(input())
routes=[]
for i in range(n):
    a=input().split()
    tup=tuple(i for i in sorted(a))
    routes.append(tup)
dup=len(routes)-len(set(routes))
print(sorted(set(routes)))
print(dup)

#18
n=int(input())
mf=''
d=0
for i in range(n):
    a, x, y=input().split()
    if abs(int(x))+abs(int(y))>d:
        d=abs(int(x))+abs(int(y))
        mf=a
print(f'the further: {mf}')
print(f'dist {d}')

#19
n=int(input())
nany=set()
nevery=set()
for i in range(n):
    s=set(input().split())
    nany=nany|s
    if i==0:
        nevery=s
    else:
        nevery=nevery&s
print(f'any {sorted(nany)}')
print(f'every {sorted(nevery)}')

#20
a, b=input().split()
ms=set(range(int(a), int(b)+1))
s=set(int(i) for i in input().split())
print(f'missing {sorted(ms-s)}')
print(f'count {len(sorted(ms-s))}')

#21
a=set(input().split())
b=set(input().split())
c=set(input().split())
print(f'exactly one {(a-b-c)|(b-a-c)|(c-b-a)}')
print(f'all three {a&b&c}')

#22
n = int(input())
lessons = []
res=set()
for i in range(n):
    name, start, end = input().split()
    lessons.append((name, int(start), int(end)))
for i in range(n):
    for j in range(i + 1, n):
        name1, s1, e1 = lessons[i]
        name2, s2, e2 = lessons[j]
        if s1 < e2 and s2 < e1:
            res.update((name1, name2))
print(sorted(res))
'''
