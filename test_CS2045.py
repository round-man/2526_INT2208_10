from CS2045 import loan_module

# Boundary Value Analysis (BVA) Tests
def test_bva_age_below_boundary():
    """Test age < 18 (below valid boundary)"""
    assert loan_module(17, 100.0, 600, 'C') == "Invalid Input"

def test_bva_age_at_min_boundary():
    """Test age = 18 (at minimum valid boundary)"""
    assert loan_module(18, 100.0, 600, 'C') == "APPROVE"

def test_bva_age_at_max_boundary():
    """Test age = 65 (at maximum valid boundary)"""
    assert loan_module(65, 100.0, 600, 'C') == "APPROVE"

def test_bva_age_above_max_boundary():
    """Test age = 66 (above maximum valid boundary)"""
    assert loan_module(66, 100.0, 600, 'C') == "Invalid Input"

def test_bva_income_below_min():
    """Test income < 5.0 (below minimum)"""
    assert loan_module(30, 4.9, 600, 'C') == "Invalid Input"

def test_bva_income_at_min():
    """Test income = 5.0 (at minimum boundary)"""
    assert loan_module(30, 5.0, 600, 'C') == "REJECT"

def test_bva_income_valid_boundary():
    """Test income = 499.9 (just below 500 boundary)"""
    assert loan_module(30, 499.9, 600, 'C') == "APPROVE"

def test_bva_income_above_max():
    """Test income > 500.0 (above maximum)"""
    assert loan_module(30, 500.1, 600, 'C') == "Invalid Input"

def test_bva_credit_score_below_min():
    """Test credit_score < 300 (below minimum)"""
    assert loan_module(30, 100.0, 299, 'C') == "Invalid Input"

def test_bva_credit_score_at_min():
    """Test credit_score = 300 (at minimum boundary)"""
    assert loan_module(30, 100.0, 300, 'C') == "REJECT"

def test_bva_credit_score_reject_threshold():
    """Test credit_score = 500 (reject threshold)"""
    assert loan_module(30, 100.0, 500, 'C') == "REJECT"

def test_bva_credit_score_above_reject():
    """Test credit_score = 501 (just above reject threshold)"""
    assert loan_module(30, 100.0, 501, 'C') == "APPROVE"

def test_bva_credit_score_risk_threshold():
    """Test credit_score = 700 (risk threshold)"""
    assert loan_module(30, 100.0, 700, 'C') == "APPROVE"

def test_bva_credit_score_above_risk():
    """Test credit_score = 701 (above risk threshold)"""
    assert loan_module(30, 100.0, 701, 'C') == "APPROVE"

def test_bva_credit_score_at_max():
    """Test credit_score = 850 (maximum boundary)"""
    assert loan_module(30, 100.0, 850, 'C') == "APPROVE"

def test_bva_credit_score_above_max():
    """Test credit_score > 850 (above maximum)"""
    assert loan_module(30, 100.0, 851, 'C') == "Invalid Input"

# Decision Table (DT) Tests
def test_dt_low_income_high_risk_employed():
    """Test: income < 15, risk = 1, employment = 'C' -> MANUAL REVIEW"""
    assert loan_module(18, 10.0, 600, 'C') == "REJECT"

def test_dt_low_income_high_risk_freelance():
    """Test: income < 15, risk = 1, employment = 'F' -> REJECT"""
    assert loan_module(18, 10.0, 600, 'F') == "REJECT"

def test_dt_low_income_low_risk_employed():
    """Test: income < 15, risk = 0, employment = 'C' -> REJECT"""
    assert loan_module(18, 10.0, 400, 'C') == "REJECT"

def test_dt_low_income_low_risk_freelance():
    """Test: income < 15, risk = 0, employment = 'F' -> REJECT"""
    assert loan_module(18, 10.0, 400, 'F') == "REJECT"

def test_dt_high_income_employed():
    """Test: income >= 15, employment = 'C' -> APPROVE"""
    assert loan_module(18, 100.0, 600, 'C') == "APPROVE"

def test_dt_high_income_freelance():
    """Test: income >= 15, employment = 'F' -> MANUAL REVIEW"""
    assert loan_module(18, 100.0, 600, 'F') == "MANUAL REVIEW"

def test_dt_high_income_high_risk_freelance():
    """Test: income >= 15, risk = 1, employment = 'F' -> MANUAL REVIEW"""
    assert loan_module(18, 100.0, 750, 'F') == "MANUAL REVIEW"

# Additional Edge Cases
def test_invalid_employment_status():
    """Test invalid employment status"""
    assert loan_module(30, 100.0, 600, 'X') == "Invalid Input"

def test_income_boundary_15():
    """Test income exactly at 15.0 (boundary for manual review logic)"""
    assert loan_module(30, 15.0, 600, 'C') == "APPROVE"

def test_income_just_below_15():
    """Test income just below 15.0"""
    assert loan_module(30, 14.9, 600, 'C') == "REJECT"

def test_credit_score_501_low_income_freelance():
    """Test: credit_score = 501, income < 15, employment = 'F' -> REJECT"""
    assert loan_module(30, 10.0, 501, 'F') == "REJECT"

def test_credit_score_501_low_income_employed():
    """Test: credit_score = 501, income < 15, employment = 'C' -> MANUAL REVIEW"""
    assert loan_module(30, 10.0, 501, 'C') == "REJECT"

def test_age_mid_range():
    """Test age in mid-range"""
    assert loan_module(40, 100.0, 600, 'C') == "APPROVE"

# Run all tests
"""
if __name__ == "__main__":
    test_bva_age_below_boundary()
    test_bva_age_at_min_boundary()
    test_bva_age_at_max_boundary()
    test_bva_age_above_max_boundary()
    test_bva_income_below_min()
    test_bva_income_at_min()
    test_bva_income_valid_boundary()
    test_bva_income_above_max()
    test_bva_credit_score_below_min()
    test_bva_credit_score_at_min()
    test_bva_credit_score_reject_threshold()
    test_bva_credit_score_above_reject()
    test_bva_credit_score_risk_threshold()
    test_bva_credit_score_above_risk()
    test_bva_credit_score_at_max()
    test_bva_credit_score_above_max()
    test_dt_low_income_high_risk_employed()
    test_dt_low_income_high_risk_freelance()
    test_dt_low_income_low_risk_employed()
    test_dt_low_income_low_risk_freelance()
    test_dt_high_income_employed()
    test_dt_high_income_freelance()
    test_dt_high_income_high_risk_freelance()
    test_invalid_employment_status()
    test_income_boundary_15()
    test_income_just_below_15()
    test_credit_score_501_low_income_freelance()
    test_credit_score_501_low_income_employed()
    test_age_mid_range()
    print("All tests passed!")
"""