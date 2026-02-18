import json

def display_info() -> None:
    with open("./nobels.json", 'r') as file:
        data = json.load(file)

    categories = []
    names = []
    countries = []

    for laureate in data['laureates']:
        name = laureate['firstname']
        if 'surname' in laureate:
            name = name + " " + laureate['surname']
        if name not in names:
            names.append(name)

        if 'bornCountryCode' in laureate:
            country = (laureate['bornCountryCode'], laureate['bornCountry'])
            if country not in countries:
                countries.append(country)

        for prize in laureate.get('prizes', []):
            if prize['category'] not in categories:
                categories.append(prize['category'])

    categories.sort()
    names.sort()
    countries.sort()
    print(categories)
    print(names)
    print(countries)
