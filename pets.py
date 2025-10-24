class Pet(object):

    def __init__(self, name, species, 
    description):
        self.name = name
        self.species = species
        self.description = description

    def get_name(self):
        return self.name

    def get_species(self):
        return self.species

    def get_description(self):
        return self.description
    
    def describe(self):
        print("%s is a %s. %s" % (self.name, self.species, self.description))

    def set_name(self, name):
        self.name = name


