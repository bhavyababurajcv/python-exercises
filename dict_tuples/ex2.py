info = {
    "info":[600,630,620],
    "ril":[1430,1490,1567],
    "mtl":[234,180,160]}


op = input("").lower().strip()
if op=="print":
    for key, value in info.items():
        print(f"{key}: {value} ==> avg: {sum(value)/len(value):.2f}")
elif op=="add":
    stock_ticker = input("Stock ticker: ").lower().strip()
    prices = input("Prices (comma separated): ")
    price_list = [float(price.strip()) for price in prices.split(",")]
    if stock_ticker.lower() in info.keys():
        info[stock_ticker].extend(price_list)
    else:
        info[stock_ticker] = price_list
    print(f"Updated info: {info}")
else:   
    print("Invalid operation")