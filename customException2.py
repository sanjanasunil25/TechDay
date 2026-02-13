class InValidNameLengthException(Exception):
    pass
class InValidNameException(Exception):
    pass

def validate(firstname, lastname):

    if len(firstname) <= 3 or len(lastname) <= 3:
        raise InValidNameLengthException("Length must be more than 3 characters")

    if not firstname.isalpha() or not lastname.isalpha():
        raise InValidNameException("Only alphabets are allowed")

    print("First Name:", firstname)
    print("Last Name:", lastname)

try:
    fname = input("Enter First Name: ")
    lname = input("Enter Last Name: ")

    validate(fname, lname)

except InValidNameLengthException as e:
    print("Error:", e)

except InValidNameException as e:
    print("Error:", e)