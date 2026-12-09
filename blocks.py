#block a
'''
n=int(input('enter n'))
a=[i for i in range(1, n+1)]
print('   ', end='')
for i in a:
    print(f'{i:>3}', end='')
print()
for i in range(1, n+1):
    print(f'{i:>3}', end='')
    for j in range(1, n+1):
        print(f'{i+j:>3}', end='')
    print()

k=int(input('enter k '))
for i in range(1, k+1):
    for i in range(1, i+1):
        print(i, end=' ')
    print()

while True:
    n=int(input('enter n >=2 '))
    if n==0:
        break
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            print(f'{n} is not prime, divisor {i}')
            break
    else:
        print(f'{n} is prime')

#block b
for i in range(3, 101):
    for j in range(2, int(i**0.5)+1):
        if i%j==0 or (i-2)%j==0:
            break
    else:
        print(f'({i-2}, {i})', end=' ')

n = int(input('enter n: '))
for i in range(1, n + 1):
    print(' ' * (n - i), end='')
    for j in range(1, i + 1):
        print(j, end='')
    for j in range(i - 1, 0, -1):
        print(j, end='')
    print()

#block c
import random

f=0
a, b, c=0, 0, 0
while True:
    a=random.randint(1, 10)
    b=random.randint(1,10)
    c=random.randint(1,10)
    if a!=b and a!=c and b!=c:
        break
for i in range(3):
    k=int(input('guess a number'))
    if k in [a, b, c]:
        f+=1
print(f'{f} correct out of 3')
print(a, b, c)
'''
word='петух'
ans='_'*5
print(ans)
while True:
    a=input()
    if a in word:
        ind=word.find(a)
        ans=ans[:ind]+a+ans[ind+1:]
        print(ans)
        if ans==word:
            print('you win')
            break
