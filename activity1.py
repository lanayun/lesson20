from datetime import date,time,datetime


today = date.today()
now = datetime.now()
print(F"today is{today}")
print("\nCurent datetime is ",now)


print("\nDate components",today.year,today.month,today.day)