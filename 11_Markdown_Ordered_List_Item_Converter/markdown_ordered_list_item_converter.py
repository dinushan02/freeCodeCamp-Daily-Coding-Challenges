def convert_list_item(text):
    # Step 1: Remove leading spaces
    text = text.lstrip()

    # Step 2: Split the number and list item text
    parts = text.split(" ", 1)

    # Step 3: Check whether both parts exist
    if len(parts) < 2:
        return "Invalid format"

    # Step 4: Check whether the first part ends with a period
    if not parts[0].endswith("."):
        return "Invalid format"

    # Step 5: Extract the number
    number = parts[0][:-1]

    # Step 6: Extract and clean the list item text
    item_text = parts[1].strip()

    # Step 7: Check whether the list item text is empty
    if not item_text:
        return "Invalid format"

    # Step 8: Validate the number
    if number.isdigit() and int(number) >= 1:
        return f"<li>{item_text}</li>"
    else:
        return "Invalid format"


# Test cases
if __name__ == "__main__":
    print(convert_list_item("1. My item"))
    print(convert_list_item(" 1.  Another item"))
    print(convert_list_item("1.My item"))
    print(convert_list_item("1 . invalid item"))
    print(convert_list_item("0. My item"))
    print(convert_list_item("2. list item text"))
    print(convert_list_item("1."))
    print(convert_list_item("1.\tMy item"))