import random
import math

X = random.randint(1, 300)
Y = random.randint(1, 300)

print('our first number is', X,'and our second is',Y)

remainder = X % Y

mathmod = math.sqrt(remainder)

print('Our modulo result is', remainder,'and the square root of that is',f'{mathmod:.2f}')
