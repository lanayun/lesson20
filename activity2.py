import random
import time

def detrandom (start,end):
    print("printing random date between ",start,end)

    randomt = random.random()
    date = '%m/%d/%Y'

    start = time.mktime(time.strptime(start,date))
    end = time.mktime(time.strptime(end,date))

    randomtime = start + randomt *(end - start)

    randomdate = time.strftime(date,time.localtime(randomtime))
    return randomdate

print("random date = ",detrandom("1/1/2016","12/12/2018"))