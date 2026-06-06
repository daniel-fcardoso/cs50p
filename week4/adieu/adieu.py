import sys, inflect

engine = inflect.engine()
names: list[str] = []

while 1:
    try:
        _names = input("Name: ").title()
        if len(_names) < 1:
            sys.exit(0)
        names.append(_names)
    except EOFError:
        print(f"\nAdieu, adieu, to {engine.join(names)}")
        break
