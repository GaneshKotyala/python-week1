#sys(system) module -- contains argv -- which stores the arguments passedw along with py file.pyt arg1 arg 2 as a list like sys.argv = ["arg1","arg2"]
import sys

try :
    print("My first name is", sys.argv[1])
    if len(sys.argv) == 3 :
        print("My last name is", sys.argv[2])
#py name.py ganesh  in command line it prints My name is ganesh 
#the sys.argv[0] stores the name of the program ir name.py
#PS E:\dec_2026\python_practice\python-week1\day3\L4> py name.py ganesh kotyala
#My first name is ganesh
#My last name is kotyala
except IndexError :
    print("a name is expected")

#sys.exit u can exit or stop the program and display a message like sys.exit("exit") will stop the program with exit message

sys.exit("exit")