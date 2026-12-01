def country_and_city(city, country, population=''):

    if population:
        city_country = city + ', ' + country + ' - ' + 'population ' + str(population)
    else:
        city_country = city + ', ' + country
        
    return city_country.title()