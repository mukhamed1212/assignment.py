def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 5:
        raise ValueError("amount must be from 1 to 5")
    return amount


def sell(stock, product, amount):
    left = stock[product]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[product] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'product: amount'")
    product_part, amount_part = line.split(":")
    product = product_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, product, amount)
    return (product, amount)


stock = {"collar": 3, "bowl": 5, "leash": 4, "brush": 2}
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        product, amount = handle_line(stock, sale)
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown product {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for product, count in sold.items():
        print(f"  {product}: {count}")

    best_product = ""
    best_count = 0
    for product, count in sold.items():
        if count > best_count:
            best_count = count
            best_product = product
    print(f"Best seller: {best_product} ({best_count} pieces)")

out_of_stock = [product for product, count in stock.items() if count == 0]
if not out_of_stock:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")