dict_countres = {
    "China":143,
    "India":136,
    "USA":32,
    "Pakistan":21,
}
def print_countries():
    for country, population in dict_countres.items():
        print(f"{country} has a population of {population} crores.")
        
def add(country_name, population):
    dict_countres[country_name] = population

def remove(country_name):
    if country_name in dict_countres:
        del dict_countres[country_name]
        print_countries()
    else:
        print(f"{country_name} not found in the dictionary.")
        
def query(country_name):
    return dict_countres.get(country_name, "Country not found.")
    
    
input_user = input("Enter your choice (print/add/remove/query/exit): ").strip().lower()
while input_user != "exit":
    if input_user == "print":
        print_countries()
    elif input_user == "add":
        country = input("Enter country name: ")
        population = int(input("Enter population in crores: "))
        add(country, population)
    elif input_user == "remove":
        country = input("Enter country name to remove: ")
        remove(country)
    elif input_user == "query":
        country = input("Enter country name to query: ")
        print(query(country))
    else:
        print("Invalid choice. Please try again.")
    
    input_user = input("Enter your choice (print/add/remove/query/exit): ").strip().lower()