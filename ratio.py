def ask(label):
    return float(input(label + ": "))

def show(name, top, bottom):
    if bottom == 0:
        print(name + ": cannot divide by zero")
    else:
        print(name + ":", round(top / bottom, 2))

assets = ask("Current assets")
inventory = ask("Inventory")
liabilities = ask("Current liabilities")
debt = ask("Total debt")
equity = ask("Shareholders' equity")

show("Current ratio", assets, liabilities)
show("Quick ratio", assets - inventory, liabilities)
show("Debt to equity", debt, equity)
