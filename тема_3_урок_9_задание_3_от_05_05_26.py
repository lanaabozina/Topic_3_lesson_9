# 1. Читаю строку, режу её на отдельные числа-строки
numbers = input().split()

# 2. Создаю множество, куда складываю те числа, которые уже попались
seen = set()

# 3. Беру каждое число из списка по очереди
for num in numbers:
    # 4. Проверяю: есть ли это число?
    if num in seen:
        print("YES")
    else:
        print("NO")
        # 5. Если числа не было, то вывожу NO и добавляю его ао множество, чтобы в следующий раз узнать
        seen.add(num)

# GitHub: https://github.com/lanaabozina/Topic_3_lesson_9.git