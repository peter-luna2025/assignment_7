def validate(ip):
    try:
        numbers = ip.split(".")
        if len(numbers) != 4:
            return False

        for num in numbers:
            # Reject if not digits
            if not num.isdigit():
                return False

            # Reject leading zeros (except "0")
            if len(num) > 1 and num[0] == "0":
                return False

            value = int(num)
            if not (0 <= value <= 255):
                return False

        return True
    except ValueError:
        return False


def main():
    ip = input("IPv4 Address: ")
    print(validate(ip))


if __name__ == "__main__":
    main()
