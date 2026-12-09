#14.1
'''
card = {'name': 'Mia', 'city': 'Kazan', 'year': 1}
print(card['name'], card['city'])
card['city'] = 'Samara'
card['course'] = 'Python'
print(card)
'''

#14.2
'''
prices = {'tea': 80, 'coffee': 120, 'juice': 100}
name = input('Product: ').strip().lower()
if name in prices:
    print(prices[name])
else:
    print('Not found')
'''

#14.3
'''
stock = {'pen': 5, 'book': 0, 'bag': 3}
total = 0
empty = []
for product, qty in stock.items():
    print(f'{product}: {qty}')
    total += qty
    if qty == 0:
        empty.append(product)
print(f'total = {total}')
print('empty =', ', '.join(empty) if empty else 'none')
'''

#14.4
'''
word = input('Word: ').lower()
counts = {}
for ch in word:
    if ch != ' ':
        counts[ch] = counts.get(ch, 0) + 1
print(counts)
'''

#14.5
'''
words = input('Sentence: ').lower().split()
if not words:
    print('No words')
else:
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    best_word = ''
    best_count = 0
    for w, count in counts.items():
        if count > best_count:
            best_word = w
            best_count = count
    print(best_word, best_count)
'''

#14.6
'''
students = {
    'Mia': {'scores': [84, 91]},
    'Leo': {'scores': [70, 80]}
}
print(students['Mia']['scores'][1])
students['Leo']['scores'].append(95)
print(students['Leo'])
'''

#14.7
'''
words = input('Words: ').split()
groups = {}
for w in words:
    length = len(w)
    if length not in groups:
        groups[length] = []
    groups[length].append(w)
print(groups)
'''

#14.8
'''
students = {
    'Mia': [80, 100],
    'Leo': [],
    'Zoe': [70]
}
overall_total = 0
overall_count = 0
for name, scores in students.items():
    if not scores:
        print(f'{name}: No grades')
    else:
        student_total = 0
        for s in scores:
            student_total += s
        avg = student_total / len(scores)
        print(f'{name}: {avg:.1f}')
        overall_total += student_total
        overall_count += len(scores)
if overall_count > 0:
    print(f'overall {overall_total / overall_count:.1f}')
else:
    print('No grades overall')
'''

#14.9
'''
students = {}
while True:
    cmd = input('Command (1-add student, 2-add grade, 3-report, 0-exit): ').strip()
    if cmd == '0':
        break
    elif cmd == '1':
        sid = input('ID: ').strip()
        name = input('Name: ').strip()
        if not sid or not name:
            print('Empty ID or name')
        elif sid in students:
            print('Duplicate ID')
        else:
            students[sid] = {'name': name, 'scores': []}
    elif cmd == '2':
        sid = input('ID: ').strip()
        if sid not in students:
            print('Unknown ID')
        else:
            score = int(input('Score (0-100): '))
            if 0 <= score <= 100:
                students[sid]['scores'].append(score)
            else:
                print('Invalid score')
    elif cmd == '3':
        if not students:
            print('No students')
        else:
            for sid, record in students.items():
                scores = record['scores']
                if not scores:
                    print(sid, record['name'], 'No grades')
                else:
                    avg = sum(scores) / len(scores)
                    print(f'{sid} {record["name"]} {avg:.1f}')
    else:
        print('Unknown command')
'''

#H14.1
'''
student = {'name': 'Mia', 'year': 1}
student['year'] = 2
student['city'] = 'Kazan'
print(student)
'''

#H14.2
'''
points = {'Ann': 12, 'Bob': 8, 'Cy': 15}
total = 0
above_10 = []
for name, pts in points.items():
    total += pts
    if pts > 10:
        above_10.append(name)
print(total)
print(', '.join(above_10))
'''

#H14.3
'''
words = input('Text: ').lower().split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)
'''

#H14.4
'''
city_by_person = {'Ann': 'A', 'Bob': 'B', 'Cy': 'A'}
people_by_city = {}
for person, city in city_by_person.items():
    if city not in people_by_city:
        people_by_city[city] = []
    people_by_city[city].append(person)
print(people_by_city)
'''

#H14.5
'''
stock1 = {'a': 2, 'b': 1}
stock2 = {'b': 3, 'c': 5}
merged = {}
for item, qty in stock1.items():
    merged[item] = qty
for item, qty in stock2.items():
    merged[item] = merged.get(item, 0) + qty
print(merged)
'''

#H14.6
students = {}
while True:
    cmd = input('Command (1-add student, 2-add grade, 3-report, 0-exit): ').strip()
    if cmd == '0':
        break
    elif cmd == '1':
        sid = input('ID: ').strip()
        name = input('Name: ').strip()
        if not sid or not name:
            print('Empty ID or name')
        elif sid in students:
            print('Duplicate ID')
        else:
            students[sid] = {'name': name, 'scores': []}
    elif cmd == '2':
        sid = input('ID: ').strip()
        if sid not in students:
            print('Unknown ID')
        else:
            score = int(input('Score (0-100): '))
            if 0 <= score <= 100:
                students[sid]['scores'].append(score)
            else:
                print('Invalid score')
    elif cmd == '3':
        if not students:
            print('No students')
        else:
            for sid, record in students.items():
                scores = record['scores']
                if not scores:
                    print(sid, record['name'], 'No grades')
                else:
                    avg = sum(scores) / len(scores)
                    highest = max(scores)
                    print(f'{sid} {record["name"]} avg={avg:.1f} max={highest}')
    else:
        print('Unknown command')
