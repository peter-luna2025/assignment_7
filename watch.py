import re


def parse(s):
    pattern = r'<iframe[^>]*src="([^"]+)"'
    match = re.search(pattern, s, flags=re.IGNORECASE)

    if match:
        return match.group(1)  # full embed URL
    return "No iframe src found"


def main():
    html = input("Html:  ")
    print(parse(html))


if __name__ == "__main__":
    main()
