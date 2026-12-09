def analyze_transactions(transactions):
  total_income = 0
  total_outcome = 0
  count_income = 0
  count_outcome = 0
  trx_count = len(transactions)
  highest_outcome_trx = {"category": "N/A", "amount": 0}
  uniq_categories = set()
  income_trx = []
  outcome_trx = []
  spent_by_category = {}
  absolute_trx = []
  unique_trx = {}
  average_outcome = 0
  original_trx = [{**tx} for tx in transactions]
  if trx_count > 0:
    uniq_categories = {tx["category"] for tx in transactions}
    income_trx = [{**tx} for tx in transactions if tx["amount"] > 0]
    outcome_trx = [{**tx} for tx in transactions if tx["amount"] < 0]
    for tx in outcome_trx:
      cat = tx["category"]
      spent_by_category[cat] = spent_by_category.get(cat, 0) + abs(tx["amount"])
    absolute_trx = [{**tx, "amount": abs(tx["amount"])} for tx in transactions]
    for tx in transactions:
      if tx["id"] not in unique_trx:
        unique_trx[tx["id"]] = tx

    for tx in transactions:
      amount = tx["amount"]
      if amount > 0:
        count_income += 1
        total_income += amount
      if amount < 0:
        count_outcome += 1
        total_outcome += amount

      if amount < int(highest_outcome_trx["amount"]):
        highest_outcome_trx = tx

  total_outcome = abs(total_outcome)
  amount_available = total_income - total_outcome
  print("=" * 32)
  print("TRANSACTION ANALYZER V2".center(32))
  print("=" * 32)

  print(f"Unique categories: {len(uniq_categories)}")
  print("Categories:")
  print(uniq_categories)
  print()
  print("Income transactions IDs:")
  print([tx["id"] for tx in income_trx])
  print()
  print("Expense transaction IDs:")
  print([tx["id"] for tx in outcome_trx])
  print()
  print("Expenses by category:")
  for key, val in spent_by_category.items():
    print(f"{key}: ${val:,.0f}")
  print()
  absolute_trx.sort(key=lambda x: x["amount"], reverse=True)
  print("Transactions sorted by absolute amount:")
  for tx in absolute_trx:
    print(
        f"  ID: {tx['id']}, Category: {tx['category']}, Amount: {tx['amount']:,.0f}")
  print()
  print("Top 3 individual expenses:")
  outcome_trx.sort(key=lambda x: abs(x["amount"]), reverse=True)
  for tx in outcome_trx[:3]:
    print(
        f"  ID: {tx['id']}, Category: {tx['category']}, Amount: {abs(tx['amount']):,.0f}")
  print()
  if len(outcome_trx) > 0:
    average_outcome = sum([abs(tx['amount']) for tx in outcome_trx]) / len(
        outcome_trx)

  print(
      f"Average expense: ${average_outcome:,.2f}")
  print()
  len_unique_trx = len(unique_trx)
  print(f"Original transactions: {trx_count}")
  print(f"Unique transactions: {len_unique_trx}")
  print(f"Remove duplicates: {trx_count - len_unique_trx}")

  print("Unique transaction IDs:")
  print([tx["id"] for tx in unique_trx.values()])

  print("Unique transactions:")
  for tx in unique_trx.values():
    print(
        f"  ID: {tx['id']}, "
        f"Category: {tx['category']}, "
        f"Amount: {tx['amount']:,}"
    )

  print(f"Original collection unchanged: {original_trx == transactions}")

  print()
  print()
  print(f"Total transactions: {trx_count}")
  print(f"Income transactions: {count_income}")
  print(f"Expense transactions: {count_outcome}")
  print(" " * 32)
  print(f"Total income: ${total_income:,.0f}")
  print(f"Total expense: {total_outcome:,.0f}")
  print(f"Available balance: {amount_available:,.0f}")
  print(" " * 32)
  if highest_outcome_trx["amount"] < 0:
    print("Highest expense:")
    print(f"  Category: {highest_outcome_trx['category']}")
    print(f"  Amount: {highest_outcome_trx['amount'] * -1:,.0f}")
  else:
    print("Highest expense: N/A")

  print(" " * 32)
  print("=" * 32)


if __name__ == "__main__":
  # CP01 — Procesamiento normal
  transactions = [
    {"id": 1, "category": "salary", "amount": 2500000},
    {"id": 2, "category": "food", "amount": -150000},
    {"id": 3, "category": "transport", "amount": -80000},
    {"id": 4, "category": "food", "amount": -120000},
    {"id": 5, "category": "housing", "amount": -600000},
    {"id": 6, "category": "bonus", "amount": 300000},
    {"id": 7, "category": "entertainment", "amount": -50000},
    {"id": 8, "category": "transport", "amount": -40000},
  ]

  print("CP01: ")
  analyze_transactions(transactions)
  print("#" * 48)

  # CP02 — Colección vacía
  transactions = []

  print("CP02: ")
  analyze_transactions(transactions)
  print("#" * 48)

  # CP03 — Solo ingresos
  transactions = [
    {"id": 1, "category": "salary", "amount": 500000},
    {"id": 2, "category": "bonus", "amount": 100000},
  ]

  print("CP03: ")
  analyze_transactions(transactions)
  print("#" * 48)

  # CP04 — Solo gastos
  transactions = [
    {"id": 1, "category": "food", "amount": -50000},
    {"id": 2, "category": "transport", "amount": -30000},
  ]

  print("CP04: ")
  analyze_transactions(transactions)
  print("#" * 48)

  # CP05 — Transacciones con monto cero
  transactions = [
    {"id": 1, "category": "salary", "amount": 500000},
    {"id": 2, "category": "adjustment", "amount": 0},
    {"id": 3, "category": "food", "amount": -50000},
    {"id": 4, "category": "adjustment", "amount": 0},
  ]

  print("CP05: ")
  analyze_transactions(transactions)
  print("#" * 48)

  # CP06 — Transacciones duplicadas
  transactions = [
    {"id": 1, "category": "salary", "amount": 500000},
    {"id": 2, "category": "food", "amount": -50000},
    {"id": 2, "category": "food", "amount": -50000},
    {"id": 3, "category": "transport", "amount": -30000},
    {"id": 1, "category": "salary", "amount": 800000},
  ]

  print("CP06: ")
  analyze_transactions(transactions)
  print("#" * 48)
