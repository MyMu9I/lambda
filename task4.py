def make_rating(students):
    return sorted(students, key=lambda i: (-i[1], i[0].lower()))
def main():
    students = [("Дими", 80), ("Лёхич", 95), ("Кирюха", 80), ("Глебас", 95)]
    rating = make_rating(students)
    print("Рейтинг:", rating)
    print("Исходный список:", students)
    list1 = []
    pust = make_rating(list1)
    print("Пустой список ->", pust)
if __name__ == "__main__":
    main()
