def loan_module(age, income, credit_score, employment):
    if not (isinstance(age,int)):
        return("Invalid Input")
    if age < 18 or age > 65: 
        return("Invalid Input")
    if not (isinstance(income,float)):
        return("Invalid Input")
    if income > 500.0 or income < 5.0:
        return("Invalid Input")
    if not (isinstance(credit_score,int)):
        return("Invalid Input")
    if credit_score < 300 or credit_score > 850:
        return("Invalid Input")
    if employment not in ("C", "F"):
        return ("Invalid Input")
    if credit_score <= 500:
        return "REJECT"
    elif credit_score <= 700:
        risk = 1
    else:
        risk = 0
    if income < 15.0:
        if not risk and employment == "C":
            return "MANUAL REVIEW"
        else:
            return "REJECT"
    else:
        if employment == "C":
            return "APPROVE"
        else:
            return"MANUAL REVIEW"