def main():
    try:
        print(convert(input("Hours: ")))
    except ValueError as e:
        print(f"Invalid input: {e}")


def convert(s):
    # Only allow "to" as separator
    if "to" not in s:
        raise ValueError("Separator must be 'to', not '-'")

    try:
        start, end = s.split("to")
        start = start.strip()
        end = end.strip()

        def to_24hr(time_str):
            parts = time_str.split()
            if len(parts) != 2:
                raise ValueError("Missing AM/PM")

            time, meridian = parts
            if ":" in time:
                hour_str, minute_str = time.split(":")
            else:
                hour_str, minute_str = time, "0"

            if not hour_str.isdigit() or not minute_str.isdigit():
                raise ValueError("Non-numeric hour/minute")

            hour = int(hour_str)
            minute = int(minute_str)

            # Validate ranges
            if not (1 <= hour <= 12):
                raise ValueError("Hour must be 1–12")
            if not (0 <= minute <= 59):
                raise ValueError("Minute must be 0–59")

            meridian = meridian.upper()
            if meridian not in ("AM", "PM"):
                raise ValueError("Meridian must be AM or PM")

            # Convert to 24-hour
            if meridian == "AM":
                if hour == 12:
                    hour = 0
            else:  # PM
                if hour != 12:
                    hour += 12

            return f"{hour:02d}:{minute:02d}"

        start_fmt = to_24hr(start)
        end_fmt = to_24hr(end)

        return f"{start_fmt} to {end_fmt}"
    except ValueError as e:
        raise e
    except Exception:
        raise ValueError("Invalid format")


if __name__ == "__main__":
    main()
