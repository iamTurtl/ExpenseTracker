from datetime import datetime
import json

def get_valid_amount(prompt, allow_cancel=False):
    while True:
        amount = input(prompt).strip()
        if allow_cancel and amount == "-1":
            return None
        try:
            amount = int(amount)
        except ValueError:
            print("Invalid input. Please enter a valid integer amount.")
            continue
        if amount <= 0:
            print("Amount must be positive. Please enter a valid integer amount.")
            continue
        return amount

def get_valid_date(prompt, allow_empty=False, allow_cancel=False):
    while True:
        date = input(prompt).strip()
        if allow_cancel and date == "-1":
            return None
        if date == "":
            if allow_empty:
                return ""
            print("Date cannot be empty. Please enter a valid date.")
            continue
        try:
            return datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

def add_expense(expenses):
    amount = get_valid_amount("Enter the expense amount: ")

    date = get_valid_date("Enter the date of the expense (YYYY-MM-DD): ")

    expense_type = input("Enter the type of expense (e.g., Food, Transport, Utilities): ").strip().title()
    if expense_type == "":
        expense_type = "Other"

    tag = input("Enter a description for the expense: ").strip()

    expense = {
        "amount": amount,
        "date": date,
        "type": expense_type,
        "tag": tag
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully.")
    print(f"Amount: {amount}, Date: {date}, Type: \"{expense_type}\", Tag: \"{tag}\"")

def edit_one_expense(expense, index):
    if index == 1:
        new_value = get_valid_amount(
            f"Enter the new amount (current: {expense['amount']})(-1 to exit): ",
            allow_cancel=True
        )
        if new_value is None:
            return "cancelled"
        expense['amount'] = new_value
        return "updated"

    elif index == 2:
        new_value = get_valid_date(
            f"Enter the new date (YYYY-MM-DD) (current: {expense['date']}) (empty to keep current, -1 to exit): ",
            allow_empty=True,
            allow_cancel=True
        )
        if new_value is None:
            return "cancelled"
        if new_value == "":
            return "unchanged"
        expense['date'] = new_value
        return "updated"

    elif index == 3:
        new_value = input(f"Enter the new type (current: \"{expense['type']}\")(-1 to exit): ").strip()
        if new_value == "-1":
            return "cancelled"
        expense['type'] = new_value.title() if new_value else "Other"
        return "updated"

    elif index == 4:
        new_value = input(f"Enter the new description (current: \"{expense['tag']}\")(-1 to exit): ").strip()
        if new_value == "-1":
            return "cancelled"
        expense['tag'] = new_value
        return "updated"

def choose_edit_option(expenses, index):
    expense = expenses[index - 1]
    while True:
        try:
            print("\nNow editing expense:")
            print(f"Amount: {expense['amount']}, Date: {expense['date']}, Type: \"{expense['type']}\", Tag: \"{expense['tag']}\"")
            print("Choose what to edit:")
            print("1. Amount")
            print("2. Date")
            print("3. Type")
            print("4. Tag")
            print("5. Exit")
            edit_choice = int(input("Enter your choice (1-5): ").strip())
            if 1 <= edit_choice <= 4:
                status = edit_one_expense(expense, edit_choice)
                if status == "cancelled":
                    print("\nEdit cancelled.")
                    continue
                elif status == "unchanged":
                    print("\nNo changes made.")
                    continue

                save_expenses(expenses)

                print("\nExpense updated successfully.")
                print(f"Amount: {expense['amount']}, Date: {expense['date']}, Type: \"{expense['type']}\", Tag: \"{expense['tag']}\"")
            elif edit_choice == 5:
                return
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

def edit_expense(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return

    while True:
        try:
            view_expenses(expenses)
            index = int(input("Enter the index of the expense to edit(-1 to exit): ").strip())
            if 1 <= index <= len(expenses):
                choose_edit_option(expenses,index)
            elif index == -1:
                return
            else:
                print(f"Invalid index. Please enter a number between 1 and {len(expenses)}.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

  
def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return

    print("\nExpenses:")
    index = 1
    print(
        f"{'No.':<5} "
        f"{'Amount':<9} "
        f"{'Date':<13} "
        f"{'Type':<14} "
        f"{'Tag'}"
    )
    for expense in expenses:
        print(
            f"{index:<5} "
            f"{expense['amount']:<9} "
            f"{expense['date']:<13} "
            f"{expense['type']:<14} "
            f"{expense['tag']}"
        )
        index += 1

def calculate_total_expenses(expenses):
    total = sum(expense['amount'] for expense in expenses)
    print(f"\nTotal Expenses: {total}")

def save_expenses(expenses):
    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=4)

def load_expenses():
    try:
        with open("expenses.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
    except json.JSONDecodeError:
        print("Unable to read expenses.json. Starting with empty data.")
        return []

def delete_expense(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return

    while True:
        if not expenses:
            print("\nNo expenses left.")
            return

        view_expenses(expenses)
        try:
            index = int(input("Enter the index of the expense to delete(-1 to exit): ").strip())
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

        if index == -1:
            return
        if not (1 <= index <= len(expenses)):
            print(f"Invalid index. Please enter a number between 1 and {len(expenses)}.")
            continue

        target = expenses[index - 1]
        print("\nNow deleting expense:")
        print(f"Amount: {target['amount']}, Date: {target['date']}, Type: \"{target['type']}\", Tag: \"{target['tag']}\"")

        while True:
            check = input(f"Are you sure you want to delete the expense at index {index}? (y/n): ").strip().lower()
            if check == 'y':
                expenses.pop(index - 1)
                save_expenses(expenses)
                print("\nExpense deleted successfully.")
                break
            elif check == 'n':
                print("\nDeletion cancelled.")
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

def summarize_by_type(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return
    sum_by_type = {}
    for expense in expenses:
        expense_type = expense['type']
        if expense_type in sum_by_type:
            sum_by_type[expense_type] += expense['amount']
        else:
            sum_by_type[expense_type] = expense['amount']
    print("\nTotal Expenses by Type:")
    for expense_type, amount in sum_by_type.items():
        print(f"{expense_type}: {amount}")

def sort_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return
    while True:
        try:
            print("\nSorting Expenses Options:")
            print("1. Sort in amount ascending order")
            print("2. Sort in amount descending order")
            print("3. Sort in date ascending order")
            print("4. Sort in date descending order")
            print("5. Sort by type")
            print("6. Exit")
            index = int(input("Enter your choice (1-6): ").strip())
            if index == 6:
                return
            if index in [1, 2, 3, 4, 5]:
                if index == 1:
                    sorted_expenses = sorted(
                        expenses,
                        key=lambda expense: expense["amount"]
                    )
                elif index == 2:
                    sorted_expenses = sorted(
                        expenses,
                        key=lambda expense: expense["amount"],
                        reverse=True
                    )
                elif index == 3:
                    sorted_expenses = sorted(
                        expenses,
                        key=lambda expense: expense["date"]
                    )
                elif index == 4:
                    sorted_expenses = sorted(
                        expenses,
                        key=lambda expense: expense["date"],
                        reverse=True
                    )
                else:
                    sorted_expenses = sorted(
                        expenses,
                        key=lambda expense: expense["type"]
                    )

                view_expenses(sorted_expenses)
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

def search_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded.")
        return

    matching_expenses = expenses.copy()
    search_conditions = {"types": [], "start_date": "", "end_date": ""}

    while True:
        print("\nCurrent Search Conditions:")
        has_condition = False
        if search_conditions["types"]:
            print(f"Type: {', '.join(search_conditions['types'])}")
            has_condition = True
        if search_conditions["start_date"]:
            print(f"Start Date: {search_conditions['start_date']}")
            has_condition = True
        if search_conditions["end_date"]:
            print(f"End Date: {search_conditions['end_date']}")
            has_condition = True
        if not has_condition:
            print("None")

        print("Matching Expenses:")
        if not matching_expenses:
            print("\nNo matching expenses found.")
        else:
            view_expenses(matching_expenses)

        print("\nSearch Expenses Options:")
        print("1. Add search condition")
        print("2. Delete search condition")
        print("3. Exit search")
        try:
            choice = int(input("Enter your choice (1-3): ").strip())
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

        if choice == 3:
            return
        elif choice == 1:
            search_conditions = add_search_condition(search_conditions)
        elif choice == 2:
            search_conditions = delete_search_condition(search_conditions)
        else:
            print("Invalid choice.")
            continue

        matching_expenses = update_search_result(expenses, search_conditions)

def add_search_condition(search_conditions):
    while True:
        print("\nSearch Conditions:")
        print("1. Search by type")
        print("2. Search by start date")
        print("3. Search by end date")
        print("4. Exit")
        try:
            sub_choice = int(input("Enter your choice (1-4): ").strip())
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

        if sub_choice == 1:
            search_term = input("Enter a type to search for: ").strip().title()
            if not search_term:
                print("Type cannot be empty.")
            elif search_term in search_conditions["types"]:
                print(f"\"{search_term}\" is already in the search conditions.")
            else:
                search_conditions["types"].append(search_term)
            return search_conditions

        elif sub_choice == 2:
            if search_conditions["start_date"]:
                print("Already have a start date condition. Your input will replace it.")
            start_date = get_valid_date(
                "Enter the start date (YYYY-MM-DD)(empty to keep current): ",
                allow_empty=True
            )
            if start_date:
                if search_conditions["end_date"] and start_date > search_conditions["end_date"]:
                    print(f"Start date cannot be later than end date ({search_conditions['end_date']}).")
                    continue
                search_conditions["start_date"] = start_date
            return search_conditions

        elif sub_choice == 3:
            if search_conditions["end_date"]:
                print("Already have an end date condition. Your input will replace it.")
            end_date = get_valid_date(
                "Enter the end date (YYYY-MM-DD)(empty to keep current): ",
                allow_empty=True
            )
            if end_date:
                if search_conditions["start_date"] and end_date < search_conditions["start_date"]:
                    print(f"End date cannot be earlier than start date ({search_conditions['start_date']}).")
                    continue
                search_conditions["end_date"] = end_date
            return search_conditions

        elif sub_choice == 4:
            return search_conditions

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
            continue
    
def delete_search_condition(search_conditions):
    if not search_conditions["types"] and not search_conditions["start_date"] and not search_conditions["end_date"]:
        print("\nNo conditions to delete.")
        return search_conditions

    print("\nCurrent Search Conditions:")
    if search_conditions["types"]:
        print(f"Type: {', '.join(search_conditions['types'])}")
    if search_conditions["start_date"]:
        print(f"Start Date: {search_conditions['start_date']}")
    if search_conditions["end_date"]:
        print(f"End Date: {search_conditions['end_date']}")

    while True:
        print("\nSelect a condition to delete:")
        print("1. Type")
        print("2. Start Date")
        print("3. End Date")
        print("4. Exit")
        try:
            sub_choice = int(input("Enter your choice (1-4): ").strip())
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

        if sub_choice == 1:
            if not search_conditions["types"]:
                print("No type conditions to delete.")
            else:
                deleted_type = input("Enter the type to delete from conditions: ").strip().title()
                if deleted_type in search_conditions["types"]:
                    search_conditions["types"].remove(deleted_type)
                else:
                    print(f"\"{deleted_type}\" not found in current conditions.")
            return search_conditions

        elif sub_choice == 2:
            if search_conditions["start_date"]:
                search_conditions["start_date"] = ""
            else:
                print("No start date condition to delete.")
            return search_conditions

        elif sub_choice == 3:
            if search_conditions["end_date"]:
                search_conditions["end_date"] = ""
            else:
                print("No end date condition to delete.")
            return search_conditions

        elif sub_choice == 4:
            print("\nDelete canceled.")
            return search_conditions

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
            continue

def update_search_result(expenses,search_conditions):
    result = []
    for expense in expenses:
        if search_conditions["types"] and expense["type"] not in search_conditions["types"]:
            continue

        if search_conditions["start_date"] and expense["date"] < search_conditions["start_date"]:
            continue

        if search_conditions["end_date"] and expense["date"] > search_conditions["end_date"]:
            continue

        result.append(expense)
    return result

def main():
    expenses = load_expenses()

    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Edit Expense")
        print("5. Delete Expense")
        print("6. Summarize Expenses by Type")
        print("7. Sort Expenses")
        print("8. Search Expenses")
        print("9. Exit")

        choice = input("Enter your choice (1-9): ").strip()

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            calculate_total_expenses(expenses)
        elif choice == '4':
            edit_expense(expenses)
        elif choice == '5':
            delete_expense(expenses)
        elif choice == '6':
            summarize_by_type(expenses)
        elif choice == '7':
            sort_expenses(expenses)
        elif choice == '8':
            search_expenses(expenses)
        elif choice == '9':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 9.")

if __name__ == "__main__":
    main()