'''11.2
n=(input())
w=len(n)
if w%2==0:
    print(n[w//2 -1:w//2+1])
else:
    print(n[w//2])
print(n[:w//2]+'|'+n[w//2:])

11.3
n=input()
m=input()
for k in range(len(n)):
    if m==n[k:]+n[:k]:
        print(f'is a rotation, shift by {k}')
        break
else:
    print('not a rotation')

11.4
n=input().strip()
n=n[0].upper()+n[1:]
if not(n.endswith('.')):
    n=n+'.'
print(n)
print(f'{len(a)} words')
n=n.lower()
a=n.split()
vw=0
for i in n:
    if i in "aeiou":
        vw+=1
print(f'{vw} vowels')
print(a.find('text'))

11.5
n=input().split()
print(max(n, key=len))
for i in range(len(n)):
    if '-' in n[i]:
        print(n[i])
s=''
for i in range(len(n)):
    s+=n[i][0].upper()+n[i][1:]+' '
print(s.strip())

#11.6
import string
alp=string.ascii_lowercase
n=input()
a=''
k=int(input('shift'))
for i in n:
    j=alp.find(i)
    if j==-1:
        a+=i
    else:
        a+=alp[(j+k)%26]
print(a)

#11.7
name=input('your full name ').lower().split()
em=input('email ')
login=name[0][0]+'.'+name[-1]
print(f'Login: {login}')
val=bool(em.count('@')==1 and em.find('@')!=0 and em[-1]!='.' and em.find('.')>em.find('@') and ' ' not in em)
print(f'email valid {val}')
if val:
    c=em.find('@')
    print(f'Domain: {em[c+1:]}')
'''
