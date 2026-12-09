#13.1

point=(3, -2)
x, y = point
new=(x+2, y-1)
print(x, y)
print(new)
print(point)

#13.2
n=[("Amina",82),("Boris",57), ("Dina",91)]
names=[]
for i in n:
    if i[1]>=60:
        names.append(i[0])
print(names)

#13.3
n=[("Amina",82),("Boris",57), ("Dina",91)]
m=['', 0]
for i in n:
    if m[1]<i[1]:
        m[0], m[1]=i[0], i[1]
print(m)

#13.4
visits = ["ann", "bob", "ann", "eve", "bob"]
people = set(visits)
print(len(visits))
print(len(people))
print(len(visits) - len(people))
print(sorted(people))

#13.5
python_club = {"ann", "bob", "dan"}
design_club = {"bob", "eve"}
either = python_club | design_club
both = python_club & design_club
python_only = python_club - design_club
design_only = design_club - python_club
one_club = python_club ^ design_club
print(sorted(either))
print(sorted(both))
print(sorted(python_only))
print(sorted(design_only))
print(sorted(one_club))

#13.6
required = {"python", "git"}
text = " python SQL python "
entered = set(text.lower().split())
ready = required <= entered
missing = required - entered
extra = entered - required
print(f"Ready: {ready}. Missing: {', '.join(sorted(missing))}. Extra: {', '.join(sorted(extra))}.")

#13.7
names = ["ann", "bob", "ann", "cy", "bob"]
seen = set()
res = []
for name in names:
    if name not in seen:
        seen.add(name)
        res.append(name)
print(res)

#13.8
raw = [" Python ", "SQL", "python", "", " ", " Git"]
res = {s.strip().lower() for s in raw if s.strip()}
print(sorted(res))
print(f"Count: {len(res)}")

#13.9
a = {"ann", "bob"}
b = {"bob", "cy"}
c = {"bob", "dan"}
one = (a - b - c) | (b - a - c) | (c - a - b)
all_three = a & b & c
print(f"Exactly one: {', '.join(sorted(one))}. All three: {', '.join(sorted(all_three))}.")

#13.10
registered = {"ann", "bob", "cy", "dan"}
logs = [
    (" Python ", "Ann"), ("python", "BOB"),
    ("Data", "bob"), ("data", "Cy"),
    ("python", "ann"), ("data", "Eve")
]
python_group = set()
data_group = set()
for topic, person in logs:
    topic = topic.strip().lower()
    person = person.strip().lower()
    if topic == "python":
        python_group.add(person)
    elif topic == "data":
        data_group.add(person)

attended = python_group | data_group
both = python_group & data_group
exactly_one = python_group ^ data_group
absent = registered - attended
unexpected = attended - registered

print(f"Attended: {sorted(attended)}")
print(f"Both: {sorted(both)}")
print(f"Exactly one: {sorted(exactly_one)}")
print(f"Absent: {sorted(absent)}")
print(f"Unexpected: {sorted(unexpected)}")
print(f"Unique visitors: {len(attended)}")