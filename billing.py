def total_calc(billing_amt,tip_perc):
    total = billing_amt *(1 + 0.01* tip_perc)
    total = round(total, 2)
    print(f"your total bill is: £{total}")

total_calc(150, 20) 