import json
with open('animales_mundo_grande.csv', 'r', encoding='utf-8') as file:
    lineas = file.readlines()
    lista_animales = []
    for linea in lineas[1:]:
        datos = linea.split(',')
        animal = {
            'Numero': datos[0],
            'Nombre': datos[1],
            'Continenete': datos[2],
            'Habitat': datos[3],
            'Especie': datos[4]
        }
        lista_animales.append(animal)
    with open('animales_mundo_grande.json', 'w', encoding='utf-8') as json_file:
        json.dump(lista_animales, json_file, indent=4,  ensure_ascii=False)
    