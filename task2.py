def parse_item(line):
    code_part, nam1, ost = line.partition("|")
    name_part, nam2, colvo = ost.partition("|")
    code = code_part.strip()
    name = name_part.strip()
    col_str = colvo.strip()
    if (nam1 == "|" and nam2 == "|" and "|" not in colvo and code != "" and name != "" and col_str.isdigit() and int(col_str) > 0):
        qty = int(col_str)
        return code.upper(), name, qty
    return None
def main():
    spisok = [
        " bk-12 | Тетрадь | 4 ",
        " pen-1|Ручка|0",
        "a-3|Ластик|два",
        "x-2|Папка"]
    for test in spisok:
        result = parse_item(test)
        print(f'"{test}" -> {result}')
if __name__ == "__main__":
    main()
