'''
#12.1
a=[18, 22, 20, 17, 25]
print(a[0], a[-1])
k=0
avg=0
for i in range(len(a)):
    if a[i]>20:
        k+=1
        avg+=a[i]
print(k, round(avg/len(a), 1))

#12.2
a=[5, 8, 11, 14, 17, 20]
b=[i for i in a if i%2==0]
print(b)

#12.3
a=[1, 2, 3, 4, 5]
print(a[2:]+a[:2])

#12.4
a=['Coco', 'Soul', 'Up']
a.append('inside out')
a[1]='Luca'
a0=a.pop(0)
print(a)
print(a0)
print(sorted(a))

#12.5
a=[12, 20, 12, 9, 15]
b=sorted(a, reverse=True)
print(b)
b.pop(-1)
print(b)
'''
#12.6
a=['a', 'b', 'a', 'c', 'b', 'd']
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)