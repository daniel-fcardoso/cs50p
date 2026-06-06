import sys
from datetime import date
import inflect

p = inflect.engine()

def convert(birthday):
    birth_date = date.fromisoformat(birthday)
    today = date.today()
    diff = today - birth_date
    minutes = diff.days * 24 * 60

    return p.number_to_words(minutes, andword="").capitalize()

def main():
    birthday = input("Date of Birth (YYYY-MM-DD): ")

    try:
        print(convert(birthday) + " minutes")
    except ValueError:
        sys.exit("Invalid date")

if __name__ == "__main__":
    main()
