#9
'''
n=int(input())
dick=[]
k=0
for i in range(n):
    a, b=input().split()
    d={'name': a, 'score': int(b)}
    dick.append(d)

for i in dick:
    if i['score']>=60:
        k+=1
        print(i['name'])
print(k)

#10
n=int(input())
dick={}
for i in range(n):
    c, st, sc=input().split()
    if c not in dick:
        dick[c]=[1, int(sc)]
    else:
        dick[c]=[dick[c][0]+1, dick[c][1]+int(sc)]
for a, b in dick.items():
    print(f'{a} {b[0]} {b[1]/b[0]:.1f}')

#11
n=int(input())
dc={}
for i in range(n):
    s=input().split()
    if len(s)==3:
        dc[s[0]]={'name': s[1], 'score': int(s[2])}
    else:
        dc[s[0]]['score']=int(s[1])
for i, d in dc.items():
    print(i, d['name'], d['score'])

#12
name=input()
year=int(input())
city=input()
dc={'name': name, 'year': year}
dc['year']=year+1
dc['city']=city
print(dc)

#13
n=int(input())
dc={}
for i in range(n):
    a, b=input().split()
    dc[a]=int(b)
print(sum(dc.values()))
for a, b in dc.items():
    if b>100:
        print(a)

#14
s=input().lower().split()
dc={}
for i in s:
    dc[i]=dc.get(i, 0)+1
print(dc)

#15
n=int(input())
dc={}
for i in range(n):
    a, b=input().split()
    if b in dc:
        dc[b].append(a)
    else:
        dc[b]=[a]
print(dc)

#16
a={'pen':2, 'book': 1}
b={'book': 3, 'bag': 5}
c=a.copy()
for i, j in b.items():
    c[i]=c.get(i, 0)+j
print(c)
print(a)
print(b)

#17
n=int(input())
dc={}
for i in range(n):
    a=input().split()
    dc[a[0]]=[int(x) for x in a[1:]]
for a, b in dc.items():
    if len(b)>0:
        print(a, max(dc[a]))
    else:
        print(a, 'no grades')

#18
s=input().lower().split()
dc={}
for i in s:
    dc[i]=dc.get(i, 0)+1
m=0
for a, b in dc.items():
    if b>m:
        m=b
        best=a
print(best, m)

#19
n=int(input())
dc={}
for i in range(n):
    a, b=input().split()
    s=(int(a), int(b))
    dc[s]=dc.get(s, 0)+1
print(len(dc))
for i, j in dc.items():
    if j>1:
        print(i, j)

#20
d={'a': 1, 'b':2}
view=d.keys()
ls=list(view)
k, v = input().split()
d[k]=int(v)
del d['a']
print(list(view))
print(ls)

#21
a={'mon': ['math'], 'tue': ['python']}
b={k:v.copy() for k, v in a.items()}
wd, s=input().split()
b[wd].append(s)
print(a)
print(b)

#22
n=int(input())
dc={}
for i in range(n):
    s=input().split()
    a=s[0]
    p=int(s[1])*int(s[2])
    dc[a]=dc.get(a, 0)+p
summ=0
for i, j in dc.items():
    print(i, j)
    summ+=j
print(summ)
#23
s=input().split()
dc={}
for i in s:
    k=tuple(sorted(i))
    if k in dc:
        dc[k].append(i)
    else:
        dc[k]=[i]
for i in dc.values():
    if len(i)>=2:
        print(i)

#24
n=int(input())
dc={}
for i in range(n):
    a=input().split()
    dc[a[0]]=[int(x) for x in a[1:]]
summ=0
k=0
for a, b in dc.items():
    if len(b)>0:
        print(f'{a} {sum(b)/len(b):.1f}')
        summ+=sum(b)
        k+=len(b)
    else:
        print(a, 'No grades')
if k>0:
    print(f'Overall: {summ/k:.1f}')
else:
    print('Overall: No grades')
'''
#25
dc={}
while True:
    a=input().split()
    if a[0]=='0':
        break
    elif a[0]=='1':
        if a[1] in dc:
            print('Duplicate ID')
        else:
            dc[a[1]]={'name': a[2], 'grades': []}
    elif a[0]=='2':
        if a[1] not in dc:
            print('Unknown ID')
        elif int(a[2])<0 or int(a[2])>100:
            print('Invalid score')
        else:
            dc[a[1]]['grades'].append(int(a[2]))
    elif a[0]=='3':
        if len(dc)==0:
            print('No students')
        else:
            for i, d in dc.items():
                if len(d['grades'])>0:
                    print(f"{i} {d['name']} {sum(d['grades'])/len(d['grades']):.1f}")
                else:
                    print(i, d['name'], 'No grades')
    else:
        print('Unknown command')
