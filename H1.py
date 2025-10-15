# WCBC libraries
from universal import universal
import utils
from utils import rf
from less import less #Oracle function  -- assume it exists for the sake of argument

def altersYesToLess(inString):
    #** HW #1: Add code needed before the call to universal()
    (progString, viaInString) = utils.DESS(inString)
    # viaInString == 2nd arg to yesViaLess
    result = universal(progString, viaInString)
    #** HW #1: Add code needed after the call to universal()
    if result == 'yes':
        try:
            num1, num2 = viaInString.split('$')
            if int(num1) < int(num2):
                return '<'
            else:
                return '>='
        except ValueError:
            return 'invalid'
    else:
        return 'anything'

def yesViaLess(progString, inString):
    #** HW #1: Add code needed before call to less()
    singleString = utils.ESS(progString, inString)
    #** HW #1: Add 2nd arg to less(), if needed.
    #** If not needed, erase '. . .'
    val = less(rf('altersYesToLess.py'), singleString)
    #** HW #1: Add code needed after call to less()
    return val

'''
HW #1: Explain why the Python code above shows that less is uncomputable.

we can assume less() exists and can always decide whether a program correctly determines the order of 2 numbers. if we can write a
program altersYesToLess which maps the positive instances of yesOnString to positive instances of less, then we can write a 
program yesViaLess which decides yesOnString using the output of less. this is a contradiction since we know yesOnString is undecidable, 
therefore less cannot exist 
'''
