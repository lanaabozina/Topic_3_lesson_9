# 1. Читаю первую строку чисел, режу её и превращаю в первое множество
set1 = set(input().split())

# 2. Читаю вторую строку чисел и превращаю во второе множество
set2 = set(input().split())

# 3. Нахожу общие числа
common_numbers = set1 & set2

# 4. Считаю, сколько таких чисел получилось, и вывожу ответ
print(len(common_numbers))

# GitHub: https://github.com/lanaabozina/Topic_3_lesson_9.git