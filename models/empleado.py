class Empleado:
    def __init__(self, dbID, nombre):
        self.dbID = dbID
        self.nombre = nombre  
        
class Repositor(Empleado):
    def __init__(self, dbID, nombre):
        self.dbID = dbID
        self.nombre = nombre
    