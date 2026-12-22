from model import predict_price

def test_small_house():
    assert predict_price(500) == 2500000

def test_medium_house():
    assert predict_price(1000) == 5000000

def test_large_house():
    assert predict_price(1500) == 7500000