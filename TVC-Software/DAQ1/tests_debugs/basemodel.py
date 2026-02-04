from pydantic import BaseModel, validator
import json


def validate(data):
    if type(data) is dict:
        if len(list(data.values())[0]) >= 4:
            print('me')


args = [1, 2, 3, 4, 5]
message = {args[0]: args[1:]}
validate(message)

