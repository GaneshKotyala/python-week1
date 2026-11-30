months = {
    "January" : 1,
    "February" : 2,
    "March" : 3,
    "April" : 4,
    "May" : 5,
    "June" : 6,
    "July" : 7,
    "August" : 8,
    "September" : 9,
    "October" : 10,
    "November" : 11,
    "December" : 12
}

while True:
    try:
        x = input("Date: ")
        try:
            mm,dd,yyyy = x.split("/")
            mm = int(mm)
            dd = int(dd)
            yyyy = int(yyyy)

        except ValueError:
        
            mml_dd, yyyy = x.split(", ")
            mml, dd = mml_dd.split(" ")
            dd = dd.replace(",","")

            if mml in months:
                mm = months[mml]
                yyyy = int(yyyy)
                dd = int(dd)
            

        if 1 <= mm <=9 and 1 <= dd <= 31 :
            if 1 <= dd <= 9 :
                print(f"{yyyy}-0{mm}-0{dd}")
                break
            else:
                print(f"{yyyy}-0{mm}-{dd}")
                break
        elif 10 <= mm <= 12 and 1 <= dd <= 31 :
            if 1 <= dd <= 9 :
                print(f"{yyyy}-{mm}-0{dd}")
                break
            else:
                print(f"{yyyy}-{mm}-{dd}")
                break
            
        else :
            continue
    except :
        continue