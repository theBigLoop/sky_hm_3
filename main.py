
#2) создать словарь levels - для уровня
#3) создать answers где будут храниться правильные и неправильные слова


#------------------------Словари Слов на русско-английском по уровню----------------------------
words_easy = { 
    "family":"семья", 
    "hand": "рука", 
    "people":"люди", 
    "evening": "вечер",
    "minute":"минута", 
}

words_medium = { 
    "believe":"верить", 
    "feel": "чувствовать", 
    "make":"делать", 
    "open": "открывать",
    "think":"думать", 
}

words_hard   = { 
    "rural":"деревенский", 
    "fortune": "удача", 
    "exercise":"упражнение", 
    "suggest": "предлагать",
    "except":"кроме", 
}
#------------------------Словарь levels - уровни, которые будет получать пользователь после решения задач-------------------------
levels = {
   0: "Нулевой", 
   1: "Так себе", 
   2: "Можно лучше", 
   3: "Норм", 
   4: "Хорошо", 
   5: "Отлично",
}
#------------------------Словарь answers где хранятся правильные и неправильные ответы----------------------------
answers = {}

#------------------------Получаем ответ пользователя----------------------------
user_level = int(input('Выберите уровень сложности: 1/2/3 '))
if user_level == 1:
    words = words_easy
elif user_level == 2:
    words = words_medium
elif user_level == 3:
    words = words_hard
else:
    print('Wrong input')  

#-------------------------Цикл для тестирования----------------------------

for eng, rus in words.items():
    print(f'{eng}, {len(rus)} букв, начинается на {rus[0]}... ')
    answer = input('Ваш ответ : ')
    if answer == rus:
        print(f'Верно, {eng} - это {rus}')
        answers[eng] = True
    else:
        print(f'Неверно, {eng} - это {rus}')
        answers[eng] = False

#-------------------------Вывод результатов----------------------------


print("Правильно отвечены слова:")
for word, bul in answers.items():
    if bul:
        print(word)


print("Неправильно отвечены слова:")
for word, bul in answers.items():
    if not bul:
        print(word)

#-------------------------Вывод уровня----------------------------

correct_count = sum(answers.values())
print("Ваш ранг:", levels[correct_count])
    

