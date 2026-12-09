#block a
'''
word = input("Введите слово: ")
ends = word[0] + word[-1] if len(word) >= 2 else word

middle = word[1:-1]

is_palindrome = word == word[::-1]

print(f"Ends: {ends}")
print(f"Middle: {middle}")
print(f"Is palindrome: {is_palindrome}")


text = "  Hello Big World  "

result = text.strip().lower().replace(" ", "_")

print(result)


date_str = "25.12.2024"

parts = date_str.split(".")
formatted_date = f"{parts[2]}-{parts[1]}-{parts[0]}"
print(formatted_date)
'''
#block b

sentence = input("Введите предложение: ")
words = sentence.split()
vowels = "aeiouyаеёиоуыэюя"
vowel_count = sum(1 for word in words if word[0].lower() in vowels)
reversed_sentence = " ".join(words[::-1])

print(f"Количество слов на гласную: {vowel_count}")
print(f"Предложение в обратном порядке: {reversed_sentence}")

text = input("Введите строку: ")
sub = input("Введите подстроку для поиска: ")

positions = []
start = 0

while True:
    index = text.find(sub, start)
    

    if index == -1:
        brea  
    positions.append(indний)
    start = index + 1

print(f"Позиции вхождений: {positions}")
print(f"Всего найдено: {len(positions)}")