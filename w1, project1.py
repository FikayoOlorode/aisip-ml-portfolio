'''Currency Exchange Calculator'''
# Fixed exchange rates (approximate for demonstration)
ngn_to_zar_rate = 0.012  # 1 NGN = 0.012 ZAR
ngn_to_kes_rate = 0.085  # 1 NGN = 0.085 KES

# Amount to convert
naira_amount = float(input('Enter amount in Naira: '))

# Operations
zar_amount = naira_amount * ngn_to_zar_rate
kes_amount = naira_amount * ngn_to_kes_rate

# Output
print(f"--- Currency Conversion ---")
print(f"Amount: ₦{naira_amount}")
print(f"Equivalent in South African Rand: R{zar_amount:.2f}")
print(f"Equivalent in Kenyan Shillings: KSh{kes_amount:.2f}")
