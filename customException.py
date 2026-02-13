def validateAge(age):
    if(age<18):
        raise LessAgeException("invalid age")
    elif(age>50):
        raise MoreAgeException("Age is more than 50")
    print(f"You are eligible {age}")
        
class LessAgeException(Exception):
    pass

class MoreAgeException(Exception):
    pass

try:
    validateAge(60)
except LessAgeException as l:
    print(l)
except MoreAgeException as m:
    print(m)