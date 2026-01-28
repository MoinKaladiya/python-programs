print("pls enter your incum:")
incum = float(input())
print("enter your fd:")
fd = float(input())
print("enter your mutual fund:")
fund = float(input())
print("enter your stocs:")
stoc = float(input())

print("enter your turm plan:")
tp = float(input())
print("enter your life lic:")
lic = float(input())
print("ente your helth inc:")
hi = float(input())

# Total Income Calculation
gross_incum = incum + fd + fund + stoc

# Deduction Calculation (Max 1.5L limit)
total_insurance = tp + lic + hi

if total_insurance > 150000:
    deduction = 150000
else:
    deduction = total_insurance

# Net Taxable Income
net_incum = gross_incum - deduction

print("Your Taxable Income is:")
print(net_incum)

tax = 0

if net_incum <= 400000:
    print("no need to pay tax")
    tax = 0

elif net_incum > 400000 and net_incum <= 800000:
    print("you have to pay 5% tax")
    tax = (net_incum - 400000) * 0.05

elif net_incum > 800000 and net_incum <= 1200000:
    print("you have to pay 10% tax")
    tax = (net_incum - 400000) * 0.10

elif net_incum > 1200000 and net_incum <= 1600000:
    print("you have to pay 15% tax")
    tax = (net_incum - 400000) * 0.15

elif net_incum > 1600000:
    print("you have to pay 20% tax")
    tax = (net_incum - 400000) * 0.20

print("Your final tax is:")
print(tax)