def Q(obj, subword):
    if subword.islower():
        return [x for x in dir(obj) if subword in x.lower()]
    else:
        return [x for x in dir(obj) if subword in x.lower()]
