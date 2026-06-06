def validate(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        return False

    for part in parts:
        if not part.isdigit():
            return False

        if (part.startswith("0") and len(part) > 1):
            return False

        num = int(part)

        if num < 0 or num > 255:
            return False

    return True
