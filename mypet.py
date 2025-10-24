from pets import Pet
my_cat = Pet("Fluffy", "Cat", "Black and white long haired")

print(my_cat.get_name())
print(my_cat.get_species())
print(my_cat.get_description())

my_cat.describe()
my_cat.set_name("Bob")
my_cat.describe()
