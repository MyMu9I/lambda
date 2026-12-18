def select_orders(codes):
    filtered = filter(lambda c: (len(c.strip()) == 8 and c.strip().upper().startswith("ORD-") and c.strip()[4:].isdigit()), codes)
    return [code.strip().upper() for code in filtered]
def main():
    spisok = [[" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"],
        []]
    for test in spisok:
        result = select_orders(test)
        print(f"{test} -> {result}")
if __name__ == "__main__":
    main()
