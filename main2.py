def analyze_products(products):
    highest_price = max (product , key=lambda p:(p['soldout'],p['price']))
    top_three = sorted(products , key=lambda p:p['price'],reverse=True)[:3]
    sold_out = [p for p in products if p.get('soldout')]
    


def Total(lst):
    total = 0
    for i in lst:
        if isinstance(i, list):
            total += Total(i) 
        else:
            total += i
    return total


lst = [1, [2, [3, 4], 5], 6]
print(f"Total is {Total(lst)}")


Products = {
 "Electronics": {"Laptop": 1200, "Phone": 800},
 "Clothes": {"Shirt": 50, "Shoes": 100},
 "Grocery": {"Rice": 20, "Milk": 10}
}
max_price=0
max_product=""
for products,items in Products.items():
    for category,price in items.items():
        if price>max_price:
            max_price=price
            max_product=category
print(max_product,"-",max_price)


def count_frequency(lst):
    freq = {}

    for i in lst:
        if isinstance(i, list):
            inner_freq = count_frequency(i)
            for key, value in inner_freq.items():
                freq[key] = freq.get(key, 0) + value
        else:
            freq[i] = freq.get(i, 0) + 1
    return freq
print(count_frequency(lst))