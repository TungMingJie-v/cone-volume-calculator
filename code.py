from math import pi
class calc:
    while (True):
        r = int(input('enter the radius of the cone: '))
        if r >= 1 and r <= 100:
            r = r
            break
        else:
            r = int(input('enter the radius of the cone (1-100): '))
            if r >= 1 and r <= 100:
                r = r
                break
    while(True):
        h = int(input('enter the height of the cone: '))
        if h >= 1 and h <= 100:
            h = h
            break
        else:
            h = int(input('enter the height of the cone (1-100): '))
            if h >= 1 and h <= 100:
                h = h
                break
    vol = (pi*r**2*h)/3
    print(f'volume of the right circular cone is {vol:.2f}')
#testing
calc()