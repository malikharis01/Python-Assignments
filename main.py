
Product = [
    {
        'id': 101,
        "name": 'Mobile 101',
        'price': 50000,
        'isSold': True,
        'disPercentage': 14,
        'category': 'mobile'
    },
    {
        'id': 102,
        "name": 'Mobile 102',
        'price': 50000,
        'isSold': True,
        'disPercentage': 12,
        'category': 'mobile'
    }
]

def return_obj(list_obj):
    resulted_list = []
    for i in list_obj:
        if i["isSold"] == True and i["disPercentage"] > 10 and i["disPercentage"] > 10:
            resulted_list.append(i)
    max = resulted_list[0]
    for j in resulted_list:
        if j['price'] > max['price']:
            max = resulted_list[j]
    return max

print(return_obj(Product))





