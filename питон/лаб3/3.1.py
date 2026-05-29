number_of_countries = int(input("Кол-во стран: "))

# Словарь для хранения соответствия город -> страна
country_city_map = {}

for country_index in range(number_of_countries):

    country_input = input(f"{country_index + 1} страна: ").split()
    country_name = country_input[0]
    cities_in_country = country_input[1:]

    for city in cities_in_country:
        country_city_map[city] = country_name

for query_number in range(3):

    city_to_find = input(f"{query_number + 1} город: ")


    if city_to_find in country_city_map:

        found_country = country_city_map[city_to_find]
        print(f"Город {city_to_find} расположен в стране {found_country}.")
    else:

        print(f"По городу {city_to_find} данных нет.")