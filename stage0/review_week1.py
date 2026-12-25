from dataclasses import dataclass
@dataclass
class Expense:
    name: str
    categories: str
    amount: float

expenses = [
    Expense("Ăn trưa","Food",45000),
    Expense("Cà phê","Food",35000),
    Expense("Mua sách","Study",150000),
    Expense("Đổ xăng","Transport",100000)
]

totals = {}
for e in expenses:
    totals[e.categories] = totals.get(e.categories, 0) + e.amount
for cat,total in totals.items():
    print(f"Category {cat}: {total:,.0f} VND")

large_expenses = [e.name for e in expenses if e.amount>=100000]
print(large_expenses)