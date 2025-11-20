fromsqlalchemyimportcreate_engine,Column,Integer,String,text 
fromsqlalchemy.ormimportdeclarative_base,sessionmaker 
# --- Configuración básica --- 
Base =declarative_base() 
engine=create_engine("sqlite:///personas.db",echo=True) 
Session=sessionmaker(bind=engine) 
session=Session() 
# --- Definición del modelo --- 
classPersona(Base): 
__tablename__ ="personas" 
id=Column(Integer,primary_key=True) 
nombre =Column(String) 
edad =Column(Integer) 
 
 
# Crear la tabla si no existe 
Base.metadata.create_all(engine) 
 
# --- Función básica de "Text-to-SQL" --- 
definterpretar_texto(texto): 
    """ 
    Interpreta una instrucción en texto simple y devuelve una acción SQL. 
    Ejemplo: 
    'agrega persona Juan 25' 
    'muestra todas las personas' 
    """ 
    palabras =texto.lower().split() 
 
    ifpalabras[0]=="agrega"andpalabras[1]=="persona": 
        nombre =palabras[2] 
        edad =int(palabras[3]) 
        nueva =Persona(nombre=nombre,edad=edad) 
        session.add(nueva) 
        session.commit() 
        returnf"Persona '{nombre}' agregada con edad {edad}" 
 
    elif texto =="muestra todas las personas": 
        personas =session.query(Persona).all() 
        if personas: 
            return"\n".join([f"{p.id}. {p.nombre} - {p.edad} años"for p 
in personas]) 
        else: 
            return"No hay personas registradas." 
 
    eliftexto.startswith("borra persona"): 
        nombre =palabras[2] 
        persona =session.query(Persona).filter_by(nombre=nombre).first() 
        if persona: 
 
            session.delete(persona) 
            session.commit() 
            returnf"Persona '{nombre}' eliminada." 
        else: 
            returnf"No se encontró la persona '{nombre}'." 
 
    else: 
        return"Instrucción no reconocida." 
 
# --- Ejemplo de uso --- 
if__name__=="__main__": 
    print("=== Sistema Text-to-SQL Básico ===") 
    print("Ejemplos:") 
    print("- agrega persona Juan 25") 
    print("- muestra todas las personas") 
    print("- borra persona Juan") 
    print("- salir\n") 
 
    whileTrue: 
        comando =input("Escribe tu instrucción: ") 
        ifcomando.lower()=="salir": 
            break 
        resultado =interpretar_texto(comando) 
        print(resultado)

