def analyze_products(products):
    highest_price = max (product , key=lambda p:(p['soldout'],p['price']))
    top_three = sorted(products , key=lambda p:p['price'],reverse=True)[:3]
    sold_out = [p for p in products if p.get('soldout')]
    