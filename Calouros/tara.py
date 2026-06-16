
# Complete the 'timeConversion' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def timeConversion(s):
    if s[8:] == 'PM':
        if s[0:2] == '12':
            hora = '13'
            hora = hora + s[2:8]
            return hora
        hora = 12 + int(s[0:2]) if s[0:1] != 0 else 12 + int(s[0:1])
        hora = str(hora) + s[2:8]
        return hora
    else:
        if s[0:2] == '12':
            hora = '00'
            hora = hora + s[2:8]
            return hora
        return s[0:8]

if __name__ == '__main__':

    s = input()

    result = timeConversion(s)
    print(result)
