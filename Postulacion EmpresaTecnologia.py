from validadorrut import validador_rut # Importa la funcion de validacion de rut desde otro archivo llamado validadorrut.py

class Postulacion:

#Clase de postulacion que solicita y valida los datos de una persona
#a traves de un formulario que solicita los datos del postulante

# * * * INICIALIZADOR * * *
#Metodo constructor

    def __init__(self):
        print("*** - - - Bienvenido al sistema de postulaciones - - - ***")
        print("Por favor, ingrese los datos del postulante a continuación:")
        self._postulante = None
        self._rut = None
        self._edad = None
        self._correo = None
        self._telefono = None
        self._anosExperiencia = None
        self._conocimientos = None
        self._pretensionessalariales = None

        self._solicitar_dato("Nombre del postulante", self.setPostulante, lambda: input('Ingrese el nombre del postulante: ').strip())
        self._solicitar_dato("RUT del postulante (ej: 12345678-K)", self.setRut, lambda: input('Ingrese el RUT del postulante (ej: 12345678-K): ').strip())
        self._solicitar_dato("Edad del postulante", self.setEdad, lambda: int(input('Ingrese la edad del postulante: ').strip()), tipo_esperado=int)
        self._solicitar_dato("Correo del postulante", self.setCorreo, lambda: input('Ingrese el correo del postulante: ').strip())
        self._solicitar_dato("Teléfono del postulante", self.setTelefono, lambda: input('Ingrese el teléfono del postulante (Solo numeros y minimo 8 digitos): ').strip())
        self._solicitar_dato("Años de experiencia del postulante", self.setAnosExperiencia, lambda: int(input('Ingrese los años de experiencia del postulante (Minimo 2 años): ').strip()), tipo_esperado=int)
        self._solicitar_dato("Conocimientos del postulante (python, sql, git)", self.setConocimientos, lambda: input('Ingrese los conocimientos del postulante (python, sql, git): ').strip().lower())
        self._solicitar_dato("Pretensiones salariales del postulante", self.setPretensionessalariales, lambda: float(input('Ingrese las pretensiones salariales del postulante: ').strip()), tipo_esperado=float)

# * * * SETTERS * * *
#Métodos para solicitar y validar los datos del postulante

    def _solicitar_dato(self, nombre_campo, metodo_setter, funcion_input, tipo_esperado=str):
        dato_valido = False
        while not dato_valido:
            try:
                if tipo_esperado == int:
                    valor = int(funcion_input())
                elif tipo_esperado == float:
                    valor = float(funcion_input())
                else: 
                    valor = funcion_input()
     
                if metodo_setter(valor):
                    dato_valido = True
                else:
                    pass 
            except ValueError:
                print(f"Error: {nombre_campo} debe ser un {tipo_esperado.__name__}. Por favor, reingrese.")
            except Exception as e:
                print(f"Ocurrió un error inesperado al ingresar {nombre_campo}: {e}. Por favor, reingrese.")
                
    def setPostulante(self, Postulante):
        if len(Postulante.strip()) > 0:
            self._postulante = Postulante 
            return True
        else:
            print("El nombre del postulante no es correcto. Por favor, reingrese los datos correctamente.")
            return False

    def setRut(self, Rut):
        if validador_rut(Rut):
            self._rut = Rut
            return True
        else:
            print("El RUT del postulante no es correcto. Por favor, reingrese los datos correctamente.")
            return False

    def setEdad(self, Edad):
        if Edad >= 18: 
            self._edad = Edad
            return True
        else:
            print("La edad del postulante debe ser mayor a 18 años. Por favor, reingrese los datos correctamente.")
            return False

    def setCorreo(self, Correo):
        if "@" in Correo and "." in Correo:
            self._correo = Correo
            return True
        else:
            print("El correo del postulante no es correcto. Por favor, reingrese los datos correctamente.")
            return False

    def setTelefono(self, Telefono):
        MIN_LONGITUD_TELEFONO = 8  
        if Telefono and Telefono.strip().isdigit():
            if len(Telefono.strip()) < MIN_LONGITUD_TELEFONO:
                print(f"El teléfono del postulante debe tener al menos {MIN_LONGITUD_TELEFONO} dígitos. Por favor, reingrese.")
                return False
            self._telefono = Telefono
            return True
        else:
            print("El teléfono del postulante no es correcto (debe contener solo números). Por favor, reingrese.")
            return False

    def setAnosExperiencia(self, AnosExperiencia):
        if AnosExperiencia > 2: 
            self._anosExperiencia = AnosExperiencia
            return True
        else:
            print("Los años de experiencia del postulante deben ser mayor a 2 años. Por favor, reingrese.")
            return False

    def setConocimientos(self, pConocimientos):
        conocimientos_validos = ["python", "sql", "git"]
        if pConocimientos.lower() in conocimientos_validos:
            self._conocimientos = pConocimientos.lower()
            return True
        else:
            print(f"Los conocimientos del postulante deben ser uno de: {', '.join(conocimientos_validos)}. Por favor, reingrese.")
            return False

    def setPretensionessalariales(self, pPretensionessalariales):
        if pPretensionessalariales >= 0:
            self._pretensionessalariales = pPretensionessalariales
            return True
        else:
            print("Las pretensiones salariales del postulante deben ser mayores o iguales a cero. Por favor, reingrese.")
            return False
            
# * * * GETTERS * * *
# Métodos para obtener los datos del postulante
    
    def getPostulante(self):
        return self._postulante

    def getRut(self):
        return self._rut

    def getEdad(self):
        return self._edad

    def getCorreo(self):
        return self._correo

    def getTelefono(self):
        return self._telefono

    def getAnosExperiencia(self):
        return self._anosExperiencia

    def getConocimientos(self):
        return self._conocimientos

    def getPretensionessalariales(self):
        return self._pretensionessalariales

# * * * STR * * *
# Método para representar la instancia de Postulacion como una cadena de texto

    def __str__(self):
        postulante_str = self.getPostulante() if self.getPostulante() is not None else "No especificado"
        rut_str = self.getRut() if self.getRut() is not None else "No especificado"
        edad_str = self.getEdad() if self.getEdad() is not None else "No especificada"
        correo_str = self.getCorreo() if self.getCorreo() is not None else "No especificado"
        telefono_str = self.getTelefono() if self.getTelefono() is not None else "No especificado"
        experiencia_str = self.getAnosExperiencia() if self.getAnosExperiencia() is not None else "No especificada"
        conocimientos_str = self.getConocimientos() if self.getConocimientos() is not None else "No especificados"
        salario_str = self.getPretensionessalariales() if self.getPretensionessalariales() is not None else "No especificadas"
        
        return (f"""
--- Datos de la Postulacion Registrada ---
**********************************\n"""
                f"Postulante: {postulante_str}\n"
                f"RUT: {rut_str}\n"
                f"Edad: {edad_str}\n"
                f"Correo: {correo_str}\n"
                f"Teléfono: {telefono_str}\n"
                f"Años de experiencia: {experiencia_str}\n"
                f"Conocimientos: {conocimientos_str}\n"
                f"Pretensiones salariales: {salario_str}")
f'''**********************************\n'''
# * * * Ejecucion del codigo * * *
if __name__ == "__main__":
    NuevaPostulacion = Postulacion()
    print(NuevaPostulacion)
    
