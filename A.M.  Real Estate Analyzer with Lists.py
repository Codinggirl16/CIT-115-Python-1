# Alexa Malone
# Assignment: Real Estate with Lists
#
# Reflection:
#
# 1. I liked how familiar things seemed after spending some
# time coding. I was able to apply what I learned from previous
# assignmanets, which helped me get through the coding process
# with fewer issues. I feel like I am becoming more comfortable
# and confident with python.
#
# 2. I struggled a little with indentation and making sure my
# variable names were consistent throughout the code. Even
# though these were small mistakes, they caused errors when I
# ran the program. However, I was able to identify and correct
# them without feeling as overwhelmed as I did in previous
# assignments.
#
# 3. A list is a way to store multiple values in one variable.
# It allows me to add, access, organize and sort information.
# In this assignment, I used a list to store property sales prices
# and perform calculations without having to create a separate
# variable for every property.
#
# 4. A list can be used in my Mini Banking System project to
# store deposits, withdrawals, and interest transactions. It
# allows the programs to keep track of each transaction and
# display the transaction history and final bank account
# statement.


# Validate the user's input
def getFloatInput(sPromptAM):
    while True:
        try:
            fValueAM = float(input(sPromptAM))
            if fValueAM > 0:
                return fValueAM
            else:
                print("Input a number that is greater than 0.")
        except ValueError:
            print("Input a number that is greater than 0.")

# Calculate the median of the sorted list.
def getMedian(lstSalesAM):
    iCountAM = len(lstSalesAM)
    iMiddleAM = iCountAM // 2

    if iCountAM % 2 == 1:
        return lstSalesAM[iMiddleAM]
    else:
        return (lstSalesAM[iMiddleAM-1]+lstSalesAM[iMiddleAM])/2

# Collect property sales values.
def main():
    lstSalesAM = []
    sContinueAM = "Y"

    while sContinueAM == "Y":
        fSalesPriceAM = getFloatInput("Enter property sales value: ")
        lstSalesAM.append(fSalesPriceAM)

        sContinueAM = input("Enter another value Y or N:").upper()

        while sContinueAM not in ("Y", "N"):
            sContinueAM = input("Enter another value Y or N:").upper()

    # Sort sales prices from lowest to highest.
    lstSalesAM.sort()

    #Display each property sales price.
    for iIndexAM, fPriceAM in enumerate(lstSalesAM, 1):
        print(f"Property {iIndexAM} $ {fPriceAM:12,.2f}")

    # Calculate the sales summary
    fMinimumAM = min(lstSalesAM)
    fMaximumAM = max(lstSalesAM)
    fTotalAM = sum(lstSalesAM)
    fAverageAM = fTotalAM / len(lstSalesAM)
    fMedianAM = getMedian(lstSalesAM)
    fCommissionAM = fTotalAM * 0.03

    # Display the sales summary as currency.
    print(f"Minimum:    ${fMinimumAM:12,.2f}")
    print(f"Maximum:    ${fMaximumAM:12,.2f}")
    print(f"Total:      ${fTotalAM:12,.2f}")
    print(f"Average:    ${fAverageAM:12,.2f}")
    print(f"Median:     ${fMedianAM:12,.2f}")
    print(f"Commission: ${fCommissionAM:12,.2f}")

main()
