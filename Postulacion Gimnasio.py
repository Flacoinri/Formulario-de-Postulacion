
from validadorrut import validador_rut #Importa la funcion validador_rut del archivo validadorrut.py

# * * * Clase Cliente * * *
#Clase que representa un sistema de registro de clientes en un gimnasio.
#Solicita y valida los datos del cliente, y les entrega un IMC (Indice de su masa corporal) y una clasificacion de su IMC.
class Cliente:
    def __init__(self):
        print("*** Bienvenido al sistema de registro y evaluación de clientes en un gimnasio ***.")
        print("Por favor, ingrese los datos del cliente a continuación:")
        
        #Atributos privados para almacenar los datos del cliente.
        self._nombre = None
        self._rut = None
        self._edad = None
        self._correo = None
        self._telefono = None
        self._peso = None
        self._altura = None 
        
# * * * Constructor * * *
#Solicita los datos al cliente y los valida cada uno de ellos.
        self._solicitar_dato("nombre del cliente", self.setNombre, lambda: input("Ingrese el nombre completo del cliente: ").strip())
        self._solicitar_dato("RUT del cliente (ej: 12345678-K)", self.setRut, lambda: input("Ingrese el RUT del cliente (ej: 12345678-K): ").strip())
        self._solicitar_dato("edad del cliente", self.setEdad, lambda: int(input("Ingrese la edad del cliente (mayor a 18 años): ").strip()), tipo_esperado=int)
        self._solicitar_dato("correo electrónico del cliente", self.setCorreo, lambda: input("Ingrese el correo electrónico del cliente: ").strip())
        self._solicitar_dato("teléfono del cliente", self.setTelefono, lambda: input("Ingrese el teléfono del cliente (solo números, mínimo 8 dígitos): ").strip())
        self._solicitar_dato("peso del cliente (kg)", self.setPeso, lambda: float(input("Ingrese el peso del cliente en kilogramos: ").strip()), tipo_esperado=float)
        self._solicitar_dato("altura del cliente (metros)", self.setAltura, lambda: float(input("Ingrese la altura del cliente en metros (ej: 1.75): ").strip()), tipo_esperado=float)
 # * * * Mutadores (Setters) * * *       
    def _solicitar_dato(self, nombre_campo, metodo_setter, funcion_input, tipo_esperado=str):
        dato_valido = False
        while not dato_valido:
            try:
                valor = None
                if tipo_esperado == int:
                    valor = int(funcion_input())
                elif tipo_esperado == float:
                    valor = float(funcion_input())
                else: 
                    valor = funcion_input()
                if metodo_setter(valor):
                    dato_valido = True
            except ValueError:
                print(f"Error: '{nombre_campo}' debe ser un número {tipo_esperado.__name__}. Por favor, reingrese.")
            except Exception as e: # Captura cualquier otro error inesperado
                print(f"Ocurrió un error inesperado al ingresar '{nombre_campo}': {e}. Por favor, reingrese.")
                
    def setNombre(self, nombre):
        if nombre and len(nombre.strip()) > 0:
            self._nombre = nombre.strip()
            return True
        else:
            print("Error: El nombre del cliente no puede estar vacio, Por favor reingrese su nombre completo.")
            self._nombre = None
            return False
    def setRut(self, rut):
        if validador_rut(rut):
            self._rut = rut.strip()
            return True
        else:
            print("Error: El RUT del cliente no esta correcto. Vuelva a ingresarlo.")
            return False        
    
    def setEdad(self, edad):
        if edad is not None and isinstance(edad, int) and edad > 17:
            self._edad = edad
            return True
        else:
            print("Error: La edad del cliente debe ser mayor a 18 años.")
            self._edad = None
            return False
            
    def setCorreo(self, correo):
        if correo and "@" in correo and "." in correo and len(correo.strip()) > 5: 
            self._correo = correo.strip()
            return True
        else:
            print("Error: El correo electrónico ingresado no es válido. Por favor, reingrese un correo electrónico válido.")
            self._correo = None
            return False
            
    def setTelefono(self, telefono):
        MIN_LONGITUD_TELEFONO = 8  
        if telefono and telefono.strip().isdigit():
            if len(telefono.strip()) >= MIN_LONGITUD_TELEFONO:
                self._telefono = telefono.strip()
                return True
            else:
                print(f"Error: El teléfono del cliente debe tener al menos {MIN_LONGITUD_TELEFONO} dígitos, Vuelva a reingresar su numero de telefono.")
                self._telefono = None
                return False
        else:
            print("Error: El teléfono del cliente no es correcto (debe contener solo números), Vuelva a reingresar su numero de telefono.")
            self._telefono = None
            return False
            
    def setPeso(self, peso):
        if peso is not None and isinstance(peso, (int, float)) and peso > 0:
            self._peso = peso
            return True
        else:
            print("Error: El peso del cliente debe ser un número mayor que 0 kg. Por favor, reingrese su peso")
            self._peso = None
            return False
    
    def setAltura(self, altura):
        if altura is not None and isinstance(altura, (int, float)) and altura > 0:
            self._altura = altura
            return True
        else:
            print("Error: La altura del cliente debe ser un número mayor que 0 metros. Por favor, reingrese su altura")
            self._altura = None
            return False
            
    def calcularIMC(self):
        if self._peso is not None and self._altura is not None and self._peso > 0 and self._altura > 0:
            imc = self._peso / (self._altura ** 2)
            return imc
        else:
            return None
        
    def clasificarIMC(self):
        imc = self.calcularIMC()
        if imc is None:
            return "No se puede clasificar el IMC debido a datos incorrectos."
        if imc < 18.5:
            return "Peso bajo"
        elif imc < 24.9:
            return "Peso Normal"
        elif imc < 29.9: # Rango: 24.9 a 29.8
            return "Sobrepeso"
        elif imc < 34.9: # Rango: 29.9 a 34.8
            return "Obesidad grado 1"
        elif imc < 39.9: # Rango: 34.9 a 39.8
            return "Obesidad grado 2"
        elif imc >= 40:  # Rango: 40 o más
            return "Obesidad grado 3"
        else:
            return "Clasificación de IMC no definida."
            
# * * * Accesadores (Get) * * *
    def getNombre(self):
        return self._nombre 
    def getRut(self):
        return self._rut 
    def getEdad(self):
        return self._edad 
    def getCorreo(self):
        return self._correo 
    def getTelefono(self):
        return self._telefono 
    def getPeso(self):
        return self._peso 
    def getAltura(self):
        return self._altura 
    def getIMC(self):
        return self.calcularIMC()
    def getClasificacionIMC(self):
        return self.clasificarIMC()
    
# * * * Metodo __str__ para mostrar los datos del cliente * * *
# * * * Obtenidos a traves de los metodos get * * *  
    def __str__(self):
        nombre = self.getNombre() 
        rut = self.getRut()
        edad = self.getEdad()
        correo = self.getCorreo()
        telefono = self.getTelefono()
        peso = self.getPeso()
        altura = self.getAltura()
        
#Se utiliza none para evitar errores o fallas en el programa si algun dato no fue ingresado.
        nombre_str = nombre if nombre is not None else "No especificado"
        rut_str = rut if rut is not None else "No especificado"
        edad_str = edad if edad is not None else "No especificada"
        correo_str = correo if correo is not None else "No especificado"
        telefono_str = telefono if telefono is not None else "No especificado"
        peso_str = peso if peso is not None else "No especificado"
        altura_str = altura if altura is not None else "No especificada"
        imc_valor = self.calcularIMC()
        imc_str = f"{imc_valor:.2f}" if imc_valor is not None else "No calculable"
        clasificacion_imc_str = self.clasificarIMC()
        
        return f"""
--- Datos del Cliente Registrado ---
**********************************

    Nombre: {nombre_str} 
    RUT: {rut_str}
    Edad: {edad_str} 
    Correo Electrónico: {correo_str} 
    Teléfono: {telefono_str}
    Estatura: {altura_str} m
    Peso: {peso_str} kg
    IMC: {imc_str}
    Clasificación IMC: {clasificacion_imc_str}
    
**********************************
"""
# * * * Ejecucion del programa * * *
if __name__ == "__main__":
    NuevoCliente = Cliente()
    print (NuevoCliente)

    