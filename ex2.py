def classificar_idade(idade):
    if idade < 12:
        return "Crianças"
    elif idade < 18:
        return "Adolescente"
    elif idade < 60:
        return "Adulto"
    else:
        return "Idoso"

print(classificar_idade(8))
print(classificar_idade(15))
print(classificar_idade(70))