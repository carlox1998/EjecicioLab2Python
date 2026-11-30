class Altavoz:
    def __init__(self, nombre, volumen):
        self.nombre = nombre
        self.volumen = volumen
        self._encendido = False
    
    
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        try:
            if not isinstance(nuevo_nombre, str):
                raise ValueError("El nombre debe ser una cadena de texto")
            if not nuevo_nombre.strip():
                raise ValueError("El nombre no puede estar vacío")        
        except ValueError:
            print("El nombre no puede estar vacío ni ser otra cosa que no sea texto se llamara Salon por defecto.")
            nuevo_nombre= "Salon"
        self._nombre = nuevo_nombre.strip()
        
    @property
    def volumen(self):
        return self._volumen
        
    @volumen.setter
    def volumen(self, new_volumen):
        try:            
            if not isinstance(new_volumen, int) or isinstance(new_volumen, bool):
               raise TypeError("El Volumen no puede ser distinto a numero entero.")
                             
            if new_volumen < 0:
                self._volumen = 0
            elif new_volumen > 100:
                self._volumen = 100
            else:
                self._volumen = new_volumen
        except TypeError:
            print("El Volumen no puede ser distinto a numero entero, se asigna valor 0")
            self._volumen = 0
        
    
    @property
    def encendido(self):
        if self._encendido:
            return "Encendido"
        else:
            return "Apagado"

    def encender(self):
        try:
            if self._encendido == True: raise ValueError("El altavoz ya está encendido")
            else: self._encendido = True            
        except ValueError:
            print("El altavoz ya está encendido")
            
    def apagar(self):
        try:
           if self._encendido == False: raise ValueError("El altavoz ya está apagado")
           else: self._encendido = False             
        except ValueError:
                print("El altavoz ya está apagado")
         
        
        
        
        
        
    '''def CheckName(self, tries):
        if not isinstance(self.nombre, str):
            raise TypeError("El nombre tiene que ser texto")
        if self.nombre.strip() == "": 
            print("Dame un nombre Valido:")
            self.nombre = input()
            if tries < 3:
                self.CheckName(tries + 1)
            else:
                print("Se han agotado los intentos, se asignará un nombre por defecto")
                self.nombre = "Altavoz"
        

    #Comprobamos si el volumen es un int y si el volumen es menor a 0, se establece en 0. Si es mayor a 100, se establece en 100
    def mod_volumen(self, new_volumen):
        if not isinstance(new_volumen, int):
            raise TypeError("El volumen debe ser un entero")
        
        if new_volumen < 0:
            self._volumen = 0
        elif new_volumen > 100:
            self._volumen = 100
        else:
            self._volumen = new_volumen'''