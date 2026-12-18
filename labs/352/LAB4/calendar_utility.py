import calendar
import datetime


def main():
    try:
        year = int(input("Enter a year: "))
        month = int(input("Enter a month (1-12): "))

        # Reject values that cannot identify a valid calendar month.
        if year < 1:
            raise ValueError("Year must be a positive number.")
        if not 1 <= month <= 12:
            raise ValueError("Month must be between 1 and 12.")
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    # calendar.month formats the selected month as a week-by-week grid.
    print(f"\nCalendar for {calendar.month_name[month]} {year}:")
    print(calendar.month(year, month))

    # Show the current date only when it belongs to the displayed month.
    today = datetime.date.today()
    if today.year == year and today.month == month:
        print(f"Today is {today.strftime('%B')} {today.day}, {today.year}.")


if __name__ == "__main__":
    main()