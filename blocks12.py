#block a
'''1
a=[int(i) for i in input().split()]
print(f'min {min(a)} max {max(a)} sum {sum(a)}')
2
a=[int(i) for i in input().split()]
for i in range(len(a)):
    if a[i]<0:
        a[i]=0
print(*a)
# 3
a=[int(i) for i in input().split()]
print(a[::-1])

#block b
# 1
a=input().split()
b=[]
for i in range(len(a)):
    if len(a[i])>4:
        b.append(a[i])
print(b)
'''
#2
a = [int(i) for i in input().split()]
b = [int(i) for i in input().split()]

result = []
i = 0
j = 0

while i < len(a) and j < len(b):
    if a[i] < b[j]:
        result.append(a[i])
        i += 1
    else:
        result.append(b[j])
        j += 1

while i < len(a):
    result.append(a[i])
    i += 1

while j < len(b):
    result.append(b[j])
    j += 1

print(result)

#block c

books = []

while True:
    cmd = input("cmd (add/move/show/exit): ").strip().lower()

    if cmd == "exit":
        break

    elif cmd == "add":
        t = input("title: ").strip()
        if any(t.lower() == b.lower() for b in books):
            print("duplicate")
        else:
            books.append(t)

    elif cmd == "move":
        f = int(input("from index: "))
        t = int(input("to index: "))
        if 0 <= f < len(books) and 0 <= t < len(books):
            books.insert(t, books.pop(f))
        else:
            print("bad index")

    elif cmd == "show":
        for i, b in enumerate(books):
            print(f"{i}: {b}")
