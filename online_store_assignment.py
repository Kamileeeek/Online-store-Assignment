# Topic: Online store (record = an order, value = order amount in tenge)

# Dataset

records = [
    {"name": "Aigerim", "category": "books",         "status": "completed", "value": 4500.50, "code": "BOO-101"},
    {"name": "Daulet",  "category": "electronics",   "status": "completed", "value": 125000,  "code": "ELE-102"},
    {"name": "Karina",  "category": "electronics",   "status": "cancelled", "value": 89900,   "code": "ELE-103"},
    {"name": "Madina",  "category": "books",         "status": "completed", "value": 3200,    "code": "BOO-104"},
    {"name": "Arystan", "category": "meat",          "status": "cancelled", "value": 21500,   "code": "MEA-105"},
    {"name": "Maxim",   "category": "dairy products","status": "completed", "value": 6800,    "code": "DAI-106"},
    {"name": "Inkar",   "category": "cosmetics",     "status": "completed", "value": 450000,  "code": "COS-107"},
    {"name": "Aigerim", "category": "cosmetics",     "status": "cancelled", "value": 2900,    "code": "COS-108"},
    {"name": "Timur",   "category": "books",         "status": "completed", "value": 5400,    "code": "BOO-109"},
    {"name": "Madina",  "category": "books",         "status": "cancelled", "value": 3900,    "code": "BOO-110"},
]

# ---------- Task 1: одно сообщение через f-строку ----------
print("\n=== Task 1: Order message ===")
order = records[1]                      
customer_name = order["name"]           
order_category = order["category"]
order_status = order["status"]
order_amount = order["value"]
print(f"Customer {customer_name} ordered {order_category}. Status: {order_status}. Amount: {order_amount:.2f} tenge.")

# ---------- Task 2: статистика ----------
print("\n=== Task 2: Summary statistics ===")
amounts = []
for r in records:
    amounts.append(r["value"])
total_amount = sum(amounts)
average_amount = total_amount / len(amounts)
print(f"Total: {total_amount:.2f} tenge")
print(f"Average: {average_amount:.2f} tenge")
print(f"Minimum: {min(amounts):.2f} tenge")
print(f"Maximum: {max(amounts):.2f} tenge")
print("The average shows how much a customer spends on a typical order.")

# ---------- Task 3: проверка кода заказа ----------
print("\n=== Task 3: Order code ===")
codes = [input("Enter order code (e.g. ELE-102): "), "ELE102", "ELE-10A"]
for raw_code in codes:
    code = raw_code.strip()                      
    if code.count("-") == 1:
        prefix, number = code.split("-") 
        if prefix != "" and number.isdigit():
            print(f"Prefix: {prefix.upper()}, number: {number}")
        else:
            print("Invalid code format")
    else:
        print("Invalid code format")

# ---------- Task 4: размер заказа ----------
print("\n=== Task 4: Order size ===")
LOWER = 5000
UPPER = 50000
for value in [-100, 4999, 5000, 49999, 50000, 50001]:
    if value < 0:
        label = "Invalid amount"
    elif value < LOWER:
        label = "small order"
    elif value < UPPER:
        label = "medium order"
    else:
        label = "large order"
    print(f"{value} tenge -> {label}")

# ---------- Task 5: работа со списком ----------
print("\n=== Task 5: List of amounts ===")
amount_list = amounts.copy()            
print("First:", amount_list[0])
print("Last:", amount_list[-1])
print("First three:", amount_list[:3])
amount_list.append(7500)  
sorted_amounts = sorted(amount_list)
print("Original:", amount_list)
print("Sorted:  ", sorted_amounts)

# ---------- Task 6: кортеж ----------
print("\n=== Task 6: Tuple ===")
order_tuple = ("Karina", "electronics", "cancelled", 89900)
name, category, status, value = order_tuple
print(f"{name}'s {category} order for {value} tenge was {status}.")

# ---------- Task 7: множества ----------
print("\n=== Task 7: Sets ===")
completed_names = set()
cancelled_names = set()
for r in records:
    if r["status"] == "completed":
        completed_names.add(r["name"])
    else:
        cancelled_names.add(r["name"])
print("Both statuses:", sorted(completed_names & cancelled_names))
print("Either status:", sorted(completed_names | cancelled_names))
print("Only completed:", sorted(completed_names - cancelled_names))
print("Only cancelled:", sorted(cancelled_names - completed_names))
print("'Both statuses' = customer has at least one completed and one cancelled order.")

# ---------- Task 8: подсчёт заказов по клиентам ----------
print("\n=== Task 8: Orders per customer ===")
counts = {}
for r in records:
    name = r["name"]
    if name in counts:
        counts[name] = counts[name] + 1 
    else:
        counts[name] = 1 
for name in sorted(counts): 
    print(f"{name}: {counts[name]}")

# ---------- Task 9: нумерация, подсчёт, фильтр ----------
print("\n=== Task 9: Numbering and filtering ===")
for number, r in enumerate(records, start=1):
    print(f"{number}. {r['code']} | {r['name']} | {r['status']} | {r['value']:.2f} tenge")

completed_count = 0
cancelled_count = 0
for r in records:
    if r["status"] == "completed":
        completed_count += 1
    else:
        cancelled_count += 1
print(f"Completed: {completed_count}, cancelled: {cancelled_count}")


large_orders = [r for r in records if r["value"] >= UPPER]
for r in large_orders:
    print(f"Large order: {r['code']} | {r['name']} | {r['value']:.2f} tenge")

# ---------- Task 10: интерактивный поиск ----------
print("\n=== Task 10: Search by customer name ===")
while True: 
    query = input("Enter customer name (or 'quit'): ").strip().lower()
    if query == "quit":
        break
    found = False
    for r in records:
        if r["name"].lower() == query:
            print(f"  {r['code']} | {r['category']} | {r['status']} | {r['value']:.2f} tenge")
            found = True
    if not found:
        print("No orders found.")

# ---------- Task 11: функции ----------
print("\n=== Task 11: Functions ===")

def normalize_name(name):
    """Remove spaces around the name and make it lowercase."""
    return name.strip().lower()

def classify_value(value):
    """Return order size: small, medium or large."""
    if value < 0:
        return "Invalid amount"
    elif value < LOWER:
        return "small order"
    elif value < UPPER:
        return "medium order"
    else:
        return "large order"

def filter_records(records, threshold):
    """Return orders with amount >= threshold."""
    result = []
    for r in records:
        if r["value"] >= threshold:
            result.append(r)
    return result

for n in ["  AIGERIM  ", "Daulet", " mAdInA"]:
    print(repr(n), "->", repr(normalize_name(n)))
for v in [-5, 5000, 50000]:
    print(v, "->", classify_value(v))
print(len(filter_records(records, 50000)), "orders >= 50000")
print(len(filter_records(records, 5000)), "orders >= 5000")
print(len(filter_records([], 5000)), "orders in empty list")


print("\n=== Task 12: Summary ===")

def summarize_records(records):
    """Return total, status counts, unique names and average amount."""
    if len(records) == 0:
        return {"total": 0, "completed": 0, "cancelled": 0, "names": [], "average": None}
    completed = 0
    cancelled = 0
    total_sum = 0
    names = set()
    for r in records:
        if r["status"] == "completed":
            completed += 1
        else:
            cancelled += 1
        total_sum += r["value"]
        names.add(r["name"])
    return {"total": len(records), "completed": completed, "cancelled": cancelled,
            "names": sorted(names), "average": total_sum / len(records)}

summary = summarize_records(records)
print("Total orders:", summary["total"])
print("Completed:", summary["completed"])
print("Cancelled:", summary["cancelled"])
print("Customers:", summary["names"])
if summary["average"] is None:
    print("Average: No data")
else:
    print(f"Average: {summary['average']:.2f} tenge")

empty = summarize_records([])
print("Empty list average:", "No data" if empty["average"] is None else empty["average"])
