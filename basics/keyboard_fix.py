# Program fixes typing errors from switching between English and Ukrainian keyboard layouts.

def keyboard_translator(text, eng_to_ukr=True):
    if not isinstance(text,str):
        return 'Text must be a string value.'

    ukr ='йцукенгшщзхїфівапролджєʼґячсмитьбю.БЮЇҐ'
    eng ='qwertzuiopü+asdfghjklöä#<yxcvbnm,.-;-*>'
    ukr_upper = ukr.upper()
    eng_upper = eng.upper()

    if eng_to_ukr:
        translation = str.maketrans(eng + eng_upper, ukr + ukr_upper)
    else:
        translation = str.maketrans(ukr + ukr_upper, eng + eng_upper)
    return text.translate(translation)

print(keyboard_translator('Фттф Ищшлщ', False))
print(keyboard_translator('Fzzf ;jqrj', True))