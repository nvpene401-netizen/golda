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
'''