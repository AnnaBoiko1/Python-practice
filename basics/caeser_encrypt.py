#A caeser cypher encrypt method.

def caeser(text, shift, encrypt=True):
    if not isinstance(text,str):
        return 'Text must be a string value.'
    if not isinstance(shift, int):
        return'Shift must be an integer value.'
    shift = shift % 26
    if not encrypt:
        shift = -shift

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:]+alphabet[:shift]

    translation = str.maketrans(
        alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper()
        )
    encrypt = text.translate(translation)
    return encrypt

print(caeser('Anna Boiko', 35, True))
print(caeser('Jwwj Kxrtx', 35, False))