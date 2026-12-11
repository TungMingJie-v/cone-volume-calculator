from math import pi
class calc:
    while (True):
        r = input('enter the radius of the cone: ')
        try:
            r = float(r)
            break
        except:
            print('enter a valid number')
    while(True):
        h = input('enter the height of the cone: ')
        try:
            h = float(h)
            break
        except:
            print('enter a valid number')
    vol = (pi*r**2*h)/3
    print(f'volume of the right circular cone is {vol:.2f}')
#testing
calc()