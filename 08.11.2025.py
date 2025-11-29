# # Boshlang'ich dictionary: student_grades
# student_grades = {"Matematika": 90, "Fizika": 85, "Informatika": 95}
#
# # 1-vazifa: Yangi fan ("Kimyo", 88) qo‘shish
# student_grades["Kimyo"] = 88
# result1 = student_grades
# print("1-vazifa natijasi:", result1)
#
# # 2-vazifa:
# student_grades["Fizika"] = 87
# result2 = student_grades
# print("2-vazifa natijasi:",
#
# # 3-vazifa: "Informatika" fanini o‘chirish
# del student_grades["Informatika"]
# result3 = student_grades
# print("3-vazifa natijasi:", result3)  # Natija: {'Matematika': 90, 'Fizika': 87, 'Kimyo': 88}
#
# # 4-vazifa:
# result4 = sum(student_grades.values())
# print("4-vazifa natijasi:", result4)  # Natija: 265
#
# # 5-vazifa:
# result5 = sum(student_grades.values()) / len(student_grades)
# print("5-vazifa natijasi:", result5)  # Natija: 88.333...
#
# # 6-vazifa: Eng yuqori bahoni topish
# result6 = max(student_grades.values())
# print("6-vazifa natijasi:", result6)  # Natija: 90
#
# # 7-vazifa: Eng past bahoni topish
# result7 = min(student_grades.values())
# print("7-vazifa natijasi:", result7)  # Natija: 87

# 8-vazifa: Fanlar ro‘yxatini chop etish
# result8 = list(student_grades.keys())
# print("8-vazifa natijasi:", result8)  # Natija: ['Matematika', 'Fizika', 'Kimyo']

# 9-vazifa:
# result9 = list(student_grades.values())
# print("9-vazifa natijasi:", result9)  # Natija: [90, 87, 88]

# 10-vazifa:
# result10 = len(student_grades) == 0
# print("10-vazifa natijasi:", result10)  # Natija: False




# Boshlang'ich dictionary: fruits
# fruits = {"olma": 5000, "banan": 12000, "uzum": 8000}

# 1-vazifa: "anor" mevani 10000 so‘m bilan qo‘shish
# fruits["anor"] = 10000
# result1 = fruits
# print("1-vazifa natijasi:", result1)  # Natija: {'olma': 5000, 'banan': 12000, 'uzum': 8000, 'anor': 10000}

# 2-vazifa: "banan" narxini 15000 ga o‘zgartirish
# fruits["banan"] = 15000
# result2 = fruits
# print("2-vazifa natijasi:", result2)  # Natija: {'olma': 5000, 'banan': 15000, 'uzum': 8000, 'anor': 10000}

# 3-vazifa: "uzum" ni o‘chirish
# del fruits["uzum"]
# result3 = fruits
# print("3-vazifa natijasi:", result3)  # Natija: {'olma': 5000, 'banan': 15000, 'anor': 10000}

# 4-vazifa: Narxlarning umumiy summasini topish
# result4 = sum(fruits.values())
# print("4-vazifa natijasi:", result4)  # Natija: 30000

# 5-vazifa: Eng qimmat mevani topish
# result5 = max(fruits, key=fruits.get)
# print("5-vazifa natijasi:", result5)  # Natija: banan

# 6-vazifa: Eng arzon mevani topish
# result6 = min(fruits, key=fruits.get)
# print("6-vazifa natijasi:", result6)  # Natija: olma

# 7-vazifa: Narxlar ro‘yxatini tartiblang
# result7 = sorted(fruits.values())
# print("7-vazifa natijasi:", result7)  # Natija: [5000, 10000, 15000]

# 8-vazifa: Dictionary uzunligini topish
# result8 = len(fruits)
# print("8-vazifa natijasi:", result8)  # Natija: 3

# 9-vazifa: "olma" narxini chop etish
# result9 = fruits.get("olma")
# print("9-vazifa natijasi:", result9)  # Natija: 5000

# 10-vazifa: Barcha mevalarni alifbo tartibida chop etish
# result10 = sorted(fruits.keys())
# print("10-vazifa natijasi:", result10)  # Natija: ['anor', 'banan', 'olma']


# 3 - masala

# cities = {"Toshkent": 2500000, "Samarqand": 550000, "Buxoro": 280000}
#
# cities["Andijon"] = 600000
# result1 = cities
# print(cities)
#
# cities["Toshkent"] =2600000
# result2 = cities
# print("2-vazifani natijasi: ", result1)
#
# del cities["Buxoro"]
# result3 = cities
# print("3-vazifani natijasi: ", result3)
#
# result4 = sum(cities.values())
# print("4-vazifani natijasi: ", result4)
#
# result5 = sum(cities.values())  / len(cities)
# print("5-vazifani natijasi: ", result5)
#
# result6 = max(cities, key=cities.get)
# print("6-vazifani natijasi: ", result6)
#
# result7 = min(cities, key=cities.get)
# print("7-vazifani natijasi: ", result7)
#
# result8 = list(cities.keys())
# print("8-vazifani natijasi: ", result8)
#
# result9 = sorted(cities.values())
# print("9-vazifani natijasi: ", result9)
#
# result10 = len(cities) == 0
# print("10-vazifani natijasi: ", result10)

# 4 - masala

# books = {"Alximik": "Paulo Koelyo", "Shaytanat": "Tohir Malik", "1984": "George Orwell"}
#
# books[("O‘tkan kunlar", "Abdulla Qodiriy")]
# result1 = books
# print(books)
#
# books["Alximik" "Paulo Coelho"]
# result2 = books
# print("2 - vazifani natijasi:" , result2)
#
# del books["1984"]
# result3 = books
# print("3 - vazifani natijasi:" , result3)













