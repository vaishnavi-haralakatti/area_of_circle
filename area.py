import sys
import math

def area_of_circle(r):
    return math.pi * r * r

if __name__ == "__main__":
    try:
        r = float(sys.argv[1])
    except IndexError:
        r = float(input("Enter radius: "))

    print("Area:", area_of_circle(r))





