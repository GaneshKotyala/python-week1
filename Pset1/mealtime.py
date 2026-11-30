def convert(time):
    y = ""
    h,m = time.split(":")
    h = float(h)
    m = int(m)
    m1 = float((m/60))
    return h + m1



x = input("Time : ")
t = convert(x)

if t >= 7 and t <= 8:
    print("breakfast time")
elif t >= 12 and t <= 13:
    print("lunch time")
elif t >= 18 and t <= 19:
    print("dinner time")