import os
from pymongo import MongoClient
from dotenv import load_dotenv

# ---------------------------------------------------------------
# CONEXIÓN (MongoDB Atlas, datos leídos del archivo .env)
# ---------------------------------------------------------------
load_dotenv()
cliente = MongoClient(os.getenv("MONGO_URI"))
bd = cliente["impulsadata"]

usuarios = bd["usuarios"]
ofertas = bd["ofertas_empleo"]
cursos = bd["cursos"]


def mostrar(titulo, documentos):
    """Muestra una lista de documentos de forma legible."""
    documentos = list(documentos)
    print(f"\n>>> {titulo}")
    print(f"    Total: {len(documentos)} documento(s)")
    for d in documentos:
        print("   ", d)


# ---------------------------------------------------------------
# DATOS DE EJEMPLO (opción 0)
# Hay usuarios con telefono = None (nulo) y usuarios sin el campo
# "linkedin" (atributo inexistente).
# ---------------------------------------------------------------
def cargar_datos():
    for nombre in ["municipios", "competencias", "empresas", "usuarios",
                   "ofertas_empleo", "cursos", "candidaturas"]:
        bd[nombre].drop()

    bd["municipios"].insert_many([
        {"nombre": "Sevilla", "provincia": "Sevilla"},
        {"nombre": "Dos Hermanas", "provincia": "Sevilla"},
        {"nombre": "Alcalá de Guadaíra", "provincia": "Sevilla"},
        {"nombre": "Utrera", "provincia": "Sevilla"},
    ])
    bd["competencias"].insert_many([
        {"nombre": "Python", "categoria": "Informática"},
        {"nombre": "SQL", "categoria": "Informática"},
        {"nombre": "Excel", "categoria": "Ofimática"},
        {"nombre": "Inglés", "categoria": "Idiomas"},
        {"nombre": "Atención al cliente", "categoria": "Comercial"},
    ])
    bd["empresas"].insert_many([
        {"nombre": "TechSur", "cif": "B11111111", "municipio": "Sevilla"},
        {"nombre": "Logística Andaluza", "cif": "B22222222", "municipio": "Dos Hermanas"},
    ])
    usuarios.insert_many([
        {"nombre": "Ana Ruiz", "email": "ana@gmail.com", "telefono": "611111111",
         "municipio": "Sevilla", "estado_laboral": "desempleado",
         "linkedin": "linkedin.com/in/anaruiz", "competencias": ["Python", "SQL"]},
        {"nombre": "Carlos Pérez", "email": "carlos@gmail.com", "telefono": None,
         "municipio": "Dos Hermanas", "estado_laboral": "desempleado",
         "competencias": ["Excel", "Inglés"]},
        {"nombre": "Lucía Martín", "email": "lucia@outlook.com", "telefono": "622222222",
         "municipio": "Sevilla", "estado_laboral": "empleado",
         "competencias": ["SQL", "Excel"]},
        {"nombre": "Alberto Díaz", "email": "alberto@gmail.com", "telefono": None,
         "municipio": "Alcalá de Guadaíra", "estado_laboral": "desempleado",
         "linkedin": "linkedin.com/in/albertodiaz", "competencias": ["Python", "Inglés", "SQL"]},
        {"nombre": "Elena Torres", "email": "elena@outlook.com", "telefono": "633333333",
         "municipio": "Utrera", "estado_laboral": "desempleado",
         "competencias": ["Atención al cliente"]},
        {"nombre": "Javier Romero", "email": "javier@gmail.com", "telefono": "644444444",
         "municipio": "Sevilla", "estado_laboral": "desempleado",
         "competencias": ["Python", "SQL", "Excel"]},
    ])
    ofertas.insert_many([
        {"titulo": "Analista de datos", "salario": 1900, "estado": "abierta",
         "empresa": "TechSur", "competencias": ["Python", "SQL"]},
        {"titulo": "Administrativo", "salario": 1300, "estado": "abierta",
         "empresa": "Logística Andaluza", "competencias": ["Excel"]},
        {"titulo": "Atención al cliente", "salario": 1100, "estado": "cerrada",
         "empresa": "Logística Andaluza", "competencias": ["Atención al cliente"]},
        {"titulo": "Desarrollador Python", "salario": 2200, "estado": "abierta",
         "empresa": "TechSur", "competencias": ["Python"]},
        {"titulo": "Técnico de soporte", "salario": 1500, "estado": "cerrada",
         "empresa": "TechSur", "competencias": ["Inglés"]},
    ])
    cursos.insert_many([
        {"nombre": "Python básico", "horas": 60, "plazas": 20, "inscritos": 20,
         "competencias": ["Python"]},
        {"nombre": "SQL desde cero", "horas": 40, "plazas": 25, "inscritos": 10,
         "competencias": ["SQL"]},
        {"nombre": "Excel avanzado", "horas": 30, "plazas": 15, "inscritos": 12,
         "competencias": ["Excel"]},
        {"nombre": "Inglés B1", "horas": 80, "plazas": 30, "inscritos": 30,
         "competencias": ["Inglés"]},
    ])
    bd["candidaturas"].insert_many([
        {"usuario": "Ana Ruiz", "oferta": "Analista de datos", "estado": "en proceso"},
        {"usuario": "Javier Romero", "oferta": "Desarrollador Python", "estado": "enviada"},
        {"usuario": "Carlos Pérez", "oferta": "Administrativo", "estado": "rechazada"},
    ])
    print("\nDatos de ejemplo cargados correctamente.")


# ---------------------------------------------------------------
# 1 - 4: INSERTAR Y ACTUALIZAR
# ---------------------------------------------------------------
def op1():
    nuevo = {"nombre": "Laura Gómez", "email": "laura@gmail.com", "telefono": "655555555",
             "municipio": "Sevilla", "estado_laboral": "desempleado",
             "competencias": ["Excel", "Inglés"]}
    r = usuarios.insert_one(nuevo)
    print("\n>>> Usuario insertado con _id:", r.inserted_id)
    print("   ", usuarios.find_one({"_id": r.inserted_id}))


def op2():
    nuevos = [
        {"nombre": "Pedro Sanz", "email": "pedro@temporal.com", "telefono": "666000001",
         "municipio": "Utrera", "estado_laboral": "desempleado", "competencias": ["SQL"]},
        {"nombre": "Marta Gil", "email": "marta@temporal.com", "telefono": "666000002",
         "municipio": "Sevilla", "estado_laboral": "desempleado", "competencias": ["Python"]},
        {"nombre": "Sergio Vela", "email": "sergio@temporal.com", "telefono": None,
         "municipio": "Dos Hermanas", "estado_laboral": "empleado", "competencias": ["Excel"]},
    ]
    r = usuarios.insert_many(nuevos)
    print("\n>>> Usuarios insertados. _id creados:", r.inserted_ids)
    mostrar("Documentos insertados", usuarios.find({"_id": {"$in": r.inserted_ids}}))


def op3():
    r = usuarios.update_one({"nombre": "Ana Ruiz"},
                            {"$set": {"telefono": "699999999"}})
    print(f"\n>>> Encontrados: {r.matched_count} | Modificados: {r.modified_count}")
    mostrar("Usuario después de actualizar", usuarios.find({"nombre": "Ana Ruiz"}))


def op4():
    r = usuarios.update_many({"municipio": "Sevilla"},
                             {"$set": {"provincia": "Sevilla"}})
    print(f"\n>>> Encontrados: {r.matched_count} | Modificados: {r.modified_count}")
    mostrar("Usuarios de Sevilla después de actualizar", usuarios.find({"municipio": "Sevilla"}))


# ---------------------------------------------------------------
# 5 - 12: FILTROS
# ---------------------------------------------------------------
def op5():
    mostrar("Usuarios del municipio Sevilla", usuarios.find({"municipio": "Sevilla"}))


def op6():
    filtro = {"municipio": "Sevilla", "estado_laboral": "desempleado"}
    mostrar("Usuarios de Sevilla Y desempleados", usuarios.find(filtro))


def op7():
    mostrar("Usuarios cuyo teléfono NO es nulo", usuarios.find({"telefono": {"$ne": None}}))


def op8():
    mostrar("Usuarios que NO tienen el atributo linkedin",
            usuarios.find({"linkedin": {"$exists": False}}))


def op9():
    mostrar("Usuarios de Sevilla, Utrera o Dos Hermanas",
            usuarios.find({"municipio": {"$in": ["Sevilla", "Utrera", "Dos Hermanas"]}}))


def op10():
    mostrar("Ofertas con salario mayor que 1500", ofertas.find({"salario": {"$gt": 1500}}))


def op11():
    filtro = {"$or": [{"salario": {"$gt": 2000}}, {"estado": "cerrada"}]}
    mostrar("Ofertas con salario > 2000 O estado cerrada", ofertas.find(filtro))


def op12():
    filtro = {"salario": {"$not": {"$gt": 1500}}}
    mostrar("Ofertas que NO tienen salario mayor que 1500", ofertas.find(filtro))


# ---------------------------------------------------------------
# 13 - 14: ELIMINAR
# ---------------------------------------------------------------
def op13():
    mostrar("Documento que se va a eliminar", usuarios.find({"nombre": "Laura Gómez"}))
    r = usuarios.delete_one({"nombre": "Laura Gómez"})
    print(f"\n>>> Documentos eliminados: {r.deleted_count}")


def op14():
    filtro = {"email": {"$regex": "@temporal.com$"}}
    mostrar("Documentos que se van a eliminar", usuarios.find(filtro))
    r = usuarios.delete_many(filtro)
    print(f"\n>>> Documentos eliminados: {r.deleted_count}")


# ---------------------------------------------------------------
# 15 - 17: ORDENAR Y LIMITAR
# ---------------------------------------------------------------
def op15():
    mostrar("Ofertas ordenadas por salario ASCENDENTE", ofertas.find().sort("salario", 1))


def op16():
    mostrar("Ofertas ordenadas por salario DESCENDENTE", ofertas.find().sort("salario", -1))


def op17():
    mostrar("Usuarios limitados a 10 registros", usuarios.find().limit(10))


# ---------------------------------------------------------------
# 18 - 20: REGEX, ARRAY Y EVALUATION
# ---------------------------------------------------------------
def op18():
    mostrar("Usuarios cuyo nombre empieza por A (regex)",
            usuarios.find({"nombre": {"$regex": "^A"}}))


def op19():
    mostrar("Usuarios que tienen las competencias Python Y SQL ($all sobre array)",
            usuarios.find({"competencias": {"$all": ["Python", "SQL"]}}))


def op20():
    mostrar("Cursos con plazas libres (plazas > inscritos, con $expr)",
            cursos.find({"$expr": {"$gt": ["$plazas", "$inscritos"]}}))


# ---------------------------------------------------------------
# MENÚ
# ---------------------------------------------------------------
MENU = {
    "0": ("Cargar datos de ejemplo (borra y vuelve a crear todo)", cargar_datos),
    "1": ("Insertar un registro", op1),
    "2": ("Insertar varios registros", op2),
    "3": ("Actualizar un registro", op3),
    "4": ("Actualizar varios registros", op4),
    "5": ("Filtrar por un atributo", op5),
    "6": ("Filtrar por varios atributos", op6),
    "7": ("Registros SIN valor nulo en un atributo", op7),
    "8": ("Registros que NO tienen un atributo", op8),
    "9": ("Registros cuyo valor está en una lista", op9),
    "10": ("Atributo numérico mayor que un valor", op10),
    "11": ("Una condición U otra (OR)", op11),
    "12": ("Registros que NO cumplen una condición (NOT)", op12),
    "13": ("Eliminar un registro", op13),
    "14": ("Eliminar varios registros", op14),
    "15": ("Búsqueda ordenada ascendente", op15),
    "16": ("Búsqueda ordenada descendente", op16),
    "17": ("Búsqueda limitada a 10 registros", op17),
    "18": ("Filtro con expresión regular", op18),
    "19": ("Filtro con operador de array", op19),
    "20": ("Filtro tipo Evaluation ($expr)", op20),
}


def main():
    try:
        cliente.admin.command("ping")
        print("NOS CONECTAMOS CORRECTAMENTE")
    except Exception as e:
        print("No se pudo conectar a MongoDB:", e)
        return

    while True:
        print("\n========== IMPULSADATA - MONGODB ==========")
        for numero, (texto, _) in MENU.items():
            print(f"{numero:>2} - {texto}")
        print(" S - Salir")
        opcion = input("\nElige una opción: ").strip().upper()

        if opcion == "S":
            print("¡Hasta luego!")
            break
        if opcion in MENU:
            MENU[opcion][1]()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()