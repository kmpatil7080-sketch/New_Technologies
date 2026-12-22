from model import predict_price
result = predict_price(1000)

print("Predicted Price:",result)





assert predict_price(500) == 2500000