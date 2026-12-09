#15.1
'''
def f121(a, b):
    return a*b

print(f121(3, 4))
print(f121(5, 0))

#15.2
def format_lane(first, last):
    f=first.lower().title()
    l=last.lower().title()
    return f + " " + l

print('hi', format_lane("mia", "LEE"))

#15.3
def final_price(price, percent=10):
    return price - (price * percent / 100)

print(final_price(100))
print(final_price(100, 20))
print(final_price(100, percent=30))

#15.4
def is_valid_score(score):
    if 0<=score<=100:
        return True
    else:
        return False
print(is_valid_score(100))
print(is_valid_score(101))
print(is_valid_score(-1))

#15.5
def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

print(average([90, 80, 70]))
print(average([]))

#15.6
def count_words(text):
    s=text.lower().strip().split()
    dc={}
    for i in s:
        dc[i]=dc.get(i,0)+1
    return dc
print(count_words('Red blue red'))
print(count_words('red'))

#15.7
def with_bonus(scores, bonus):
    a=[i+bonus if i+bonus<=100 else 100 for i in scores ]
    return a

s=[80, 98]
print(with_bonus(s, 5))
print(s)

#15.8
def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

def summary(scores):
    if not scores:
        return {'count': len(scores), 'average': average(scores), 'highest': None}
    return {'count': len(scores), 'average': average(scores), 'highest': max(scores)}

print(summary([80, 100]))
'''
#15.9
def average(scores):
    if not scores:
        return None
    return sum(scores) / len(scores)

def add_student(students, sid, name):
    if students.get(sid) is not None and sid!="" and name!="":
        return False
    students[sid]=name
    return True

def add_grade(students, sid, score):
    if (students.get(sid) is not None or sid!="" or score<0 or score>100):
        return False
    students[sid]['scores'].append(score)
    students[sid]['average'] = average(students[sid]['scores'])
    return True

#остальное потом сделаю