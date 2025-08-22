import os

def calculate_monthly_payment(principal, annual_rate, year):
        rate = annual_rate / 100 / 12
        
        months = years * 12
        
        payment = (principal * rate) / (1 - (1 + rate) ** -months) 
        return payment
#medelande till själv, problemet var return payment och det skulle inte stå pass

os.system('cls')
    
principal = float(input("lånebelopp:" ))
annual_rate = float(input("Årsränta: (%): "))
years = int(input("Löptid (år: "))

 
payment = calculate_monthly_payment(principal, annual_rate, years)

print(f"Din månatliga betalning är: {payment:.2f} kr")
