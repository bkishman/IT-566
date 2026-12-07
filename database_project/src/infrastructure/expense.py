### Contains the definition for the Expense class

import json


class Expense():
    """Implements an Expense entity."""
    def __init__(self)->None:
        self.id:int = 0
        self.report_number:str = ""
        self.report_date:str = ""
        self.expense_date:str = ""
        self.category_id:int = 0
        self.category:str = ""
        self.amount:float = 0.0
        self.description:str = ""

    def __str__(self)->str:
        return self.to_json()

    def __repr__(self)->str:
        return self.to_json()

    def to_json(self)->str:
        return json.dumps(self.__dict__, default=str)