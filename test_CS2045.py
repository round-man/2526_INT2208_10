from CS2045 import loan_module

def test_bva_age_below_boundary():
    assert loan_module(17, 100.0, 600, 'C') == "Invalid Input"

def test_bva_age_at_min_boundary():
    assert loan_module(18, 100.0, 600, 'C') == "APPROVE"

def test_bva_age_at_max_boundary():
    assert loan_module(65, 100.0, 600, 'C') == "APPROVE"

def test_bva_age_above_max_boundary():
    assert loan_module(66, 100.0, 600, 'C') == "Invalid Input"

def test_bva_income_below_min():
    assert loan_module(30, 4.9, 600, 'C') == "Invalid Input"

def test_bva_income_at_min():
    assert loan_module(30, 5.0, 600, 'C') == "REJECT"

def test_bva_income_valid_boundary():
    assert loan_module(30, 499.9, 600, 'C') == "APPROVE"

def test_bva_income_above_max():
    assert loan_module(30, 500.1, 600, 'C') == "Invalid Input"

def test_bva_credit_score_below_min():
    assert loan_module(30, 100.0, 299, 'C') == "Invalid Input"

def test_bva_credit_score_at_min():
    assert loan_module(30, 100.0, 300, 'C') == "REJECT"

def test_bva_credit_score_reject_threshold():
    assert loan_module(30, 100.0, 500, 'C') == "REJECT"

def test_bva_credit_score_above_reject():
    assert loan_module(30, 100.0, 501, 'C') == "APPROVE"

def test_bva_credit_score_risk_threshold():
    assert loan_module(30, 100.0, 700, 'C') == "APPROVE"

def test_bva_credit_score_above_risk():
    assert loan_module(30, 100.0, 701, 'C') == "APPROVE"

def test_bva_credit_score_at_max():
    assert loan_module(30, 100.0, 850, 'C') == "APPROVE"

def test_bva_credit_score_above_max():
    assert loan_module(30, 100.0, 851, 'C') == "Invalid Input"

def test_dt_low_income_high_risk_employed():
    assert loan_module(18, 10.0, 600, 'C') == "REJECT"

def test_dt_low_income_high_risk_freelance():
    assert loan_module(18, 10.0, 600, 'F') == "REJECT"

def test_dt_low_income_low_risk_employed():
    assert loan_module(18, 10.0, 400, 'C') == "REJECT"

def test_dt_low_income_low_risk_freelance():
    assert loan_module(18, 10.0, 400, 'F') == "REJECT"

def test_dt_high_income_employed():
    assert loan_module(18, 100.0, 600, 'C') == "APPROVE"

def test_dt_high_income_freelance():
    assert loan_module(18, 100.0, 600, 'F') == "MANUAL REVIEW"

def test_dt_high_income_high_risk_freelance():
    assert loan_module(18, 100.0, 750, 'F') == "MANUAL REVIEW"

def test_invalid_employment_status():
    assert loan_module(30, 100.0, 600, 'X') == "Invalid Input"

def test_income_boundary_15():
    assert loan_module(30, 15.0, 600, 'C') == "APPROVE"

def test_income_just_below_15():
    assert loan_module(30, 14.9, 600, 'C') == "REJECT"

def test_credit_score_501_low_income_freelance():
    assert loan_module(30, 10.0, 501, 'F') == "REJECT"

def test_credit_score_501_low_income_employed():
    assert loan_module(30, 10.0, 501, 'C') == "REJECT"

def test_age_mid_range():
    assert loan_module(40, 100.0, 600, 'C') == "APPROVE"

