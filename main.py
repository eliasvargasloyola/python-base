def analyze_transactions(transactions):
  total_income = 0
  total_outcome = 0
  count_income = 0
  count_outcome = 0
  trx_count = len(transactions)
  highest_outcome_trx = {"category": "N/A", "amount": 0}
  if trx_count > 0:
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

  total_outcome = total_outcome * -1
  amount_available = total_income - total_outcome
  print("=" * 32)
  print("      TRANSACTION ANALYZER      ")
  print("=" * 32)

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
    print(f"  Amount: {highest_outcome_trx['amount']*-1:,.0f}")
  else:
    print("Highest expense: N/A")

  print(" " * 32)
  print("=" * 32)


if __name__ == '__main__':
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
  print("CP02: ")
  analyze_transactions([])
  print("#" * 48)
  print("CP03: ")
  transactions = [
    {"id": 1, "category": "salary", "amount": 500000},
    {"id": 2, "category": "bonus", "amount": 100000},
  ]
  analyze_transactions(transactions)
  print("#" * 48)
  print("CP04: ")
  transactions = [
    {"id": 1, "category": "food", "amount": -50000},
    {"id": 2, "category": "transport", "amount": -30000},
  ]
  analyze_transactions(transactions)
  print("#" * 48)
  print("CP05: ")
  transactions = [
    {"id": 1, "category": "salary", "amount": 500000},
    {"id": 2, "category": "adjustment", "amount": 0},
    {"id": 3, "category": "food", "amount": -50000},
    {"id": 4, "category": "adjustment", "amount": 0},
  ]
  analyze_transactions(transactions)
  print("#" * 48)
