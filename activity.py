def hotel(nights):
    return 140*nights


def plane(city):
    if "charlotte" == city:
        return 183
    elif "tampa"==city:
        return 220
    elif "pittsburgh"==city:
        return 222
    elif "los angeles"==city:
        return 475
def car(days):
    if days>=7:
        return 40*days - 50
    elif days>=3:
        return 40*days - 20
    else:
        return 40*days

def trip(city,days,money):
    return car(days)+hotel(days)+plane(city)+money
print("cost of car:",car(5))

print("cost of plane:",plane(5))

print("cost of hotel:",hotel(7))

print("total cost:",trip("los angeles",7,500))

print(trip("tampa",6,500))