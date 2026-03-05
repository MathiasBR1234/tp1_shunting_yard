class Erreur(Exception):
    pass


def tokenize(expression: str) -> list[str]:
    tokens = []    
    for charactere in expression:
        
        if charactere in "0123456789+-*/().":  
            if len(tokens) > 0 and charactere in "0123456789.":
                # vérification division par zéro avant concaténation
                if charactere == "0" and tokens[-1] == "/":
                    raise Erreur(f"Expression invalide: division par zéro.")
                peu_concat = tokens[-1] not in "+*/()" or (tokens[-1] == '-' and (len(tokens) == 1 or tokens[-2] in "+-*/("))
                if peu_concat:
                    tokens[-1] = tokens[-1] + charactere
                else:
                    tokens.append(charactere)
            elif charactere in "+*/" and (len(tokens)==0 or tokens[-1] in "+-*/("):
                raise Erreur(f"Expression invalide: opérateur ({charactere}) mal placé ou en trop.") 
            else:
                tokens.append(charactere)
        else:
            raise Erreur(f"Opérateur inconnu: Caractère ({charactere}) invalide.")
        for elements in tokens:
            if elements.count(".") > 1 or elements==".":
                raise Erreur(f"expression invalide: nombre mal formé ({elements}).")
    if tokens.count("(") != tokens.count(")"):
        raise Erreur(f"Expression invalide: paranthèses non appariées.")
              
    return tokens

def infix_to_postfix(tokens: list[str]) -> list[str]:
    priorite = {'+': 1, '-': 1, '*': 2, '/': 2}
    sortie = []
    pile = []
    
    for token in tokens:
        #si le token est un nombre (entier, à virgule ou négatif), on l'ajoute à la sortie
        if token.isnumeric() or token.replace('.','',1).isnumeric() or (token.startswith('-') and token[1:].isnumeric()) or (token.startswith('-') and token[1:].replace('.','',1).isnumeric()):
            sortie.append(token)
        #si le token est un opérateur, on dépile les opérateurs de la pile qui ont une priorité supérieure ou égale à celle du token, puis on empile le token
        elif token in priorite:
            while pile and pile[-1] in priorite and priorite[pile[-1]] >= priorite[token]:
                sortie.append(pile.pop())
            pile.append(token)
        #si le token est une parenthèse ouvrante, on l'empile
        elif token == '(':
            pile.append(token)
        #si le token est une parenthèse fermante, on dépile jusqu'à la parenthèse ouvrante
        elif token == ')':
            while pile and pile[-1] != '(':
                sortie.append(pile.pop())
            pile.pop()
    #quand tous les tokens ont été traités, on dépile les opérateurs restants
    return sortie + pile[::-1]          


def evaluate_postfix(tokens: list[str]) -> float:
    pile = []
   
    for token in tokens:
   
        if token.isnumeric() or token.replace('.','',1).isnumeric() or (token.startswith('-') and token[1:].isnumeric()) or (token.startswith('-') and token[1:].replace('.','',1).isnumeric()):
            pile.append(float(token))
   
        elif token in "+-*/":
            b = pile.pop()
            a = pile.pop()

            if token == "+":
                pile.append(a+b)
   
            elif token == "-":
                pile.append(a-b)
   
            elif token == "*":
                pile.append(a*b)
   
            elif token == "/":
                pile.append(a/b)
   
    return pile[0]


x = tokenize("(9-5)")
print(x)