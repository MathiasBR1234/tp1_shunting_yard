def tokenize(expression: str) -> list[str]:
    tokens = []
    for charactere in expression:
        if charactere in "0123456789+-*/().":
            if len(tokens)>0 and charactere in "0123456789." and tokens[-1] not in "+-*/()":
                tokens[-1] = tokens[-1] + charactere
            else:
                tokens.append(charactere)
    return tokens

def infixe_a_postfixe(tokens: list[str]) -> list[str]:
    priorite = {'+': 1, '-': 1, '*': 2, '/': 2}
    sortie = []
    pile = []
    for token in tokens:
        if token.isnumeric() or token.replace('.','',1).isnumeric():
            sortie.append(token)
        elif token in priorite:
            while pile and pile[-1] in priorite and priorite[pile[-1]] >= priorite[token]:
                sortie.append(pile.pop())
            pile.append(token)
        elif token == '(':
            pile.append(token)
        elif token == ')':
            while pile and pile[-1] != '(':
                sortie.append(pile.pop())
            pile.pop()
    return sortie + pile[::-1]          

    
    
    
    


x = tokenize("3+4*2/(1-5)")
print(x)
print(infixe_a_postfixe(x))