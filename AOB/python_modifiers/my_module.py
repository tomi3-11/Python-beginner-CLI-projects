PUBLIC_VALUE = 10
_INTERNAL_VALUE = 20

def _helper():
    return _INTERNAL_VALUE


def compute():
    return PUBLIC_VALUE + _helper()
