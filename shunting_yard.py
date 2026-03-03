def tokenize(expression: str) -> list[str]:
    tokens = []
    for charactere in expression:
        if charactere in "0123456789+-*/().":
            if len(tokens)>0 and charactere in "0123456789." and tokens[-1] not in "+-*/()":
                tokens[-1] = tokens[-1] + charactere
            else:
                tokens.append(charactere)
    return tokens


x = tokenize("10.99+4*2.75-(3/2)")
print(x)