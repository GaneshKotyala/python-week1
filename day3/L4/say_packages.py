import cowsay
#cowsay is a package installed using pip install cowsay
#more packages in pypi.org
import sys

if len(sys.argv) == 2 :
    cowsay.cow("hello, " + sys.argv[1])
    #prints out a ascii art of a cow saying hello + the argument
    #there are other things like trex
    cowsay.trex("Raaawrrrrrrrrr")