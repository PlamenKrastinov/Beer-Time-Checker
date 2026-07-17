time = input()

if " " in time and ":" in time:
    hour_minutes, slot = time.split()
    hour,minutes = hour_minutes.split(":")

    if hour.isdigit() and minutes.isdigit() and 0 < int(hour) <= 12 and 0 <= int(minutes) <= 59 and ( slot == "PM" or slot == "AM"):
        hour,minutes = int(hour), int(minutes)

        if slot == "PM":
            hour += 12

        if 12 <= hour < 24 or hour < 3:
            print("beer time")

        else:
            print("non-beer time")

    else:
        print("invalid time")

else:
    print("invalid time")