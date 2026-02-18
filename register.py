class Register:

    _ACCEPTED_BILL_TYPES: list[int] = [5, 10, 20]

    def __init__(self):

        self._register = {}

        for bill_type in self._ACCEPTED_BILL_TYPES:
            
            self._register[bill_type] = 0

