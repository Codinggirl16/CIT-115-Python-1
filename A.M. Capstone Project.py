# Name: Alexa Malone
# Assignment: Capstone Coding Project - Python Mini Banking System
# Reflection:
# What I liked: What I liked most about this project was seeing my banking
# systemfinally work after spending so much time correcting my mistakes. It
# gave me a sense of accomplishment and made me realize how much I have learned
# throughout the semester. My biggest struggles were indentation, syntax errors,
# and making sure my variables were spelled correctly. At times, I felt frustrated
# and overwhelmed, but I remained determined to complete the project. Throughout
# this semester, I learned how to use functions, loops, conditional statements,
# lists, and mathematical calculations. Earlier assignments helped me understand
# these concepts individually before combining them into one larger program. This
# project taught me the importance of patience, problem-solving, and paying
# attention to detail. I am extremely proud of myself for not giving up, even
# when programming became challenging.

import math


# Add a deposit and record the transaction.
def PromptForInput(sPromptAM):
    while True:
        try:
            fAmountAM = float(input(sPromptAM))
            if fAmountAM > 0 and math.isfinite(fAmountAM):
                return fAmountAM
        except ValueError:
            pass
        print("Enter a number that is > 0")

# Add a deposit and record the transaction.
def Deposit(fBalanceAM, lstHistoryAM):
    fAmountAM = PromptForInput("Enter deposit amount:")
    fBalanceAM += fAmountAM
    lstHistoryAM.append(["Deposited:", fAmountAM])
    print(f"Deposit successful! New Balance:${fBalanceAM:10,.2f}")
    return fBalanceAM

# Prevent overdrafts, then subtract and record a valid withdrawal.
def Withdrawal(fBalanceAM, lstHistoryAM):
    fAmountAM = PromptForInput("Enter withdrawal amount:")
    if fAmountAM > fBalanceAM:
       print("Insufficient funds.")
    else:
        fBalanceAM -= fAmountAM
        lstHistoryAM.append(["Withdrew:",fAmountAM])
        print(f"Withdrawal successful! New Balance:${fBalanceAM:10,.2f}")
    return fBalanceAM

# Display the existing balance.
def CheckBalance(fBalanceAM):
    print(f"Your current balance is: ${fBalanceAM:10,.2f}")


# Build formatted transaction history for the screen or statement.
def FormatHistory(lstHistoryAM):
    lstLinesAM = ["Transaction History:", "+" + "-" * 48 + "+"]

    for sTypeAM, fAmountAM in lstHistoryAM:
        lstLinesAM.append(f"| {sTypeAM:<30}${fAmountAM:15,.2f} |")

    if not lstHistoryAM:
        lstLinesAM.append(f"| {'No transactions.':<46}|")

    lstLinesAM.append("+"+"-"*48+"+")
    return "\n".join(lstLinesAM)

# Display all successful transactions.
def TransactionHistory(lstHistoryAM):
    print(FormatHistory(lstHistoryAM))

# Calculate one month's interest from the annual percentage rate.
def InterestApplication(fBalanceAM,lstHistoryAM):
    if fBalanceAM <= 0:
        print("No balance available to earn interest.")
        return fBalanceAM

    fRateAM = PromptForInput("Enter interest rate:")
    fInterestAM = round(fBalanceAM * fRateAM/100/12, 2)
    fBalanceAM += fInterestAM
    lstHistoryAM.append(["Interest:",fInterestAM])
    print(f"Interest applied:${fInterestAM:10,.2F}! New Balance: $ {fBalanceAM:10,.2f}")
    return fBalanceAM

# Save the bank statement, including when there are zero transactions.
def ProduceStatement(fBalanceAM, lstHistoryAM):
    with open("amBankStatements.txt", "w") as fileStatementAM:
        fileStatementAM.write("Alexa Malone's Python Mini Banking Sysytem\n")
        if len(lstHistoryAM) > 0:
            fileStatementAM.write(FormatHistory(lstHistoryAM) + "\n")
        fileStatementAM.write(f"Number of transactions: {len(lstHistoryAM)}\n")
        fileStatementAM.write(f"Ending Balance: {fBalanceAM:12,.2f}|n")

# Start an empty account and continue displaying the menu until exit def main ():
def main():
    fBalanceAM = 0.0
    lstHistoryAM = []
    sOptionAM = ""

    while sOptionAM != "6":
        print("\n Welcome to Alexa Malone's Python Mini Banking System")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")
        sOptionAM = input("Choose an option (1-6):").strip()

        if sOptionAM == "1":
            fBalanceAM = Deposit(fBalanceAM,lstHistoryAM)
        elif sOptionAM == "2":
            fBalanceAM = Withdrawal(fBalanceAM,lstHistoryAM)
        elif sOptionAM == "3":
             CheckBalance(fBalanceAM)
        elif sOptionAM == "4":
            TransactionHistory(lstHistoryAM)
        elif sOptionAM == "5":
            fBalanceAM = InterestApplication(fBalanceAM,lstHistoryAM)
        elif sOptionAM == "6":
            ProduceStatement(fBalanceAM,lstHistoryAM)

            print ("Thank you for using the banking system and statement generated. Goodbye!")
        else:
            print("Please choose an option from 1 to 6.")

main()
        
        
