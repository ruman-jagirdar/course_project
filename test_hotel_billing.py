from hotel_billing import classify_guest

def test_premium_guest():
    assert classify_guest(25000) == "Premium Guest"

def test_gold_guest():
    assert classify_guest(17000) == "Gold Guest"

def test_silver_guest():
    assert classify_guest(12000) == "Silver Guest"

def test_regular_guest():
    assert classify_guest(7000) == "Regular Guest"

def test_budget_guest():
    assert classify_guest(3000) == "Budget Guest"
