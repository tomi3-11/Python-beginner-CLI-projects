from my_module import *

print(PUBLIC_VALUE) # Work -> 10
print(_INTERNAL_VALUE) # NameError: not imported by '*'
