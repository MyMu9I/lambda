def clean_names(text):
    words = text.strip().split()
    format = []
    for word in words:
        format.append(word.capitalize())
    return ", ".join(format)
def main():
    spisok = [
        "   аННА    иВАН   МАРИЯ  ",
        "   пЕТР   ",
        "      ",
        ""]
    for test in spisok:
        result = clean_names(test)
        print(f'"{test}" -> "{result}"')
if __name__ == "__main__":
    main()
