def can_enter(age: int, accompanied_by_adult: bool, has_ticket: bool) -> bool:
    """Return True if the customer is allowed to enter the theater."""
    return (age >= 13 or accompanied_by_adult) and has_ticket


def main() -> None:
    print("Movie theater admission check")
    try:
        age = int(input("Enter age: ").strip())
    except ValueError:
        print("Invalid age. Please enter a whole number.")
        return

    adult_input = input("Accompanied by an adult? (yes/no): ").strip().lower()
    if adult_input in {"yes", "y"}:
        accompanied_by_adult = True
    elif adult_input in {"no", "n"}:
        accompanied_by_adult = False
    else:
        print("Invalid answer for adult accompaniment. Use yes or no.")
        return

    ticket_input = input("Has a valid ticket? (yes/no): ").strip().lower()
    if ticket_input in {"yes", "y"}:
        has_ticket = True
    elif ticket_input in {"no", "n"}:
        has_ticket = False
    else:
        print("Invalid answer for ticket status. Use yes or no.")
        return

    if can_enter(age, accompanied_by_adult, has_ticket):
        print("Allowed to Enter")
    else:
        print("Not Allowed to Enter")


if __name__ == "__main__":
    main()
