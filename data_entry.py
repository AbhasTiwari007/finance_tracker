from datetime import datetime

date_format = "%d-%m-%Y"
CATEGORY = {"I":"Income", "E":"Expense"}


def get_date(prompt, allow_default=False):
    date_str = input(prompt)
    if allow_default and not date_str:
        return datetime.today().strftime(date_format)
    try:
        valid_date = datetime.strptime(date_str,date_format)
        return valid_date.strftime(date_format)
    except ValueError:
        print("Invalid date format. Please enter the date in DD-MM-YYYY format.")
        return get_date(prompt, allow_default)      


def get_amount():
    amount  = float(input("Enter the amount: " ))
    try:
        if amount <= 0:
            raise ValueError("Amount must be a number greater than zero.")
        return amount
    except ValueError as e:
        print(e)
        return get_amount()


def get_category():
    category = input("Enter the category ('I' for Income, 'E' for expense): ").upper()
    if category in CATEGORY:
        return CATEGORY[category]
    else:
        print("Invalid category. Please enter 'I' for Income or 'E' for Expense.")
        return get_category()
    

def get_description():
    return input("Enter a description for the entry(optional): ")


