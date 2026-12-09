'''9.1
n=int(input('enter n'))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(f'{i*j:>3}', end='')
    print()
9.2
n=int(input())
for i in range(1, n+1):
    for j in range(1, i+1):
        print(f'{i*j:>3}', end='')
    print()

9.3
n=int(input())
a=0
for i in range(1, 10):
    for j in range(1, 10):
        if i*j==n:
            print(f'{i}*{j}')
            a==1
if a==0:
    print('not in the table')

9.4
n=int(input())
for i in range(1, n+1):
    print('*'*i)
for i in range(n, -1, -1):
    print('*'*i)

9.5
n=int(input())

for i in range(n//2, -1, -1):
    print(f'{'*'*(n-2*i):^{n}}')

9.6
n=int(input())
for i in range(1, n+1):
    if i==1 or i==n:
        print("*"*n)
    else:
        print('*'+" "*(n-2)+'*')

#9.7 
n=int(input('enter n >=2 '))
for i in range(2, int(n**0.5)+1):
    if n%i==0:
        print(f'{n} is not prime, divisor {i}')
        break
else:
    print(f'{n} is prime')

#9.8
n=int(input('enter n '))
c=0
for i in range(2, n+1):
    for j in range(2, int(i**0.5)+1):
        if i%j==0:
            break
    else:
        c+=1
        print(i, end=' ')
print(f'\n{c}')

#9.9
n=int(input('enter n '))
d=2
while n>1:
    while n%d==0:
        print(d, end=' ')
        n=n//d
    d+=1

#9.10
import random

secret=random.randint(1, 100)
n=7
while n>0:
    guess=int(input())
    if 1<=guess<=100:
        n-=1
    else:
        print('out of range')
    if guess>secret:
        print('too high')
    elif guess<secret:
        print('too low')
    else:
        print('correct')
        break
else:
    print('out of guesses, secret was', secret)

#9.11
import random
secret=int(input('enter secret number'))
n=7
low=1
high=100
while n>0:
    print((low+high)//2)
    c=input('h/l/y')
    if low>high:
        print('player cheated')
        break
    if c=='h':
        low=((low+high)//2)+1
        n-=1
    elif c=='l':
        high=((low+high)//2)-1
        n-=1
    else:
        print('correct')
        break
else:
    print('out of guesses')
'''
#9.12
import random
plays=0
best=0
while True:
    secret=random.randint(1, 100)
    n=7
    while n>0:
        guess=int(input())
        if 1<=guess<=100:
            n-=1
        else:
            print('out of range')
        if guess>secret:
            print('too high')
        elif guess<secret:
            print('too low')
        else:
            print('correct')
            best=7-n
            break
    else:
        print('out of guesses, secret was', secret)
    plays+=1
    if input('play again?')=='y':
        continue
    else:
        break
print(f'best {best} tries in {plays} plays')
ff27dbda-19b0-478e-ae89-3be3a79b1622
🔔

 Актуальные ссылки

 В связи с блокировками сохраните инструкцию по входу на сайт!

Основной домен (через VPN) 
 https://nblsp.at

Если не открывается (можно без VPN) 
 https://blsprut.top

В случае блокировки включим blsprut2.top

 Ссылка для TOR-браузера

 http://bsbotnetxfs7dxkn3mru6vscti3ewqmgw3jtsoonxnhkluqww7snmzqd.onion