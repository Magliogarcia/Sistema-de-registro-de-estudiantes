import sqlite3
import random

DB_PATH = "database.db"

def generar_datos_masivos():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Limpiar tablas previas
    cursor.execute("DELETE FROM representantes")
    cursor.execute("DELETE FROM estudiantes")

    nombres = ["Carlos", "Ana", "Pedro", "Sofía", "Miguel", "Laura", "José", "María", "Luis", "Elena"]
    apellidos = ["Pérez", "Gómez", "Rodríguez", "Díaz", "Torres", "Castro", "Sánchez", "Silva", "Ruiz", "Herrera"]
    discapacidades = ["Mental", "Motora", "Visual", "Auditiva", "Intelectual", "Síndrome de Down"]

    print("Generando 80 registros...")

    for i in range(1, 81):
        # Crear datos aleatorios
        nom1, nom2 = random.choice(nombres), random.choice(nombres)
        ape1, ape2 = random.choice(apellidos), random.choice(apellidos)
        cedula = str(30000000 + i)
        anio = random.randint(2021, 2026)
        fecha_ingreso = f"{random.randint(10, 28):02d}/{random.randint(10, 12):02d}/{anio}"
        
        # Insertar estudiante
        cursor.execute("""
            INSERT INTO estudiantes (primer_nombre, segundo_nombre, primer_apellido, segundo_apellido, 
            cedula, fecha_nacimiento, codigo_patria, codigo_discapacidad, tipo_discapacidad, fecha_ingreso, fecha_egreso)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (nom1, nom2, ape1, ape2, cedula, "01/01/2010", f"PAT-{i}", f"DIS-{i}", random.choice(discapacidades), fecha_ingreso, ""))

        est_id = cursor.lastrowid

        # Insertar representante
        cursor.execute("""
            INSERT INTO representantes (estudiante_id, primer_nombre, segundo_nombre, primer_apellido, segundo_apellido,
            cedula, direccion, correo, telefono)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (est_id, "Rep_"+nom1, "", "Rep_"+ape1, "", f"1{cedula}", "Av. Principal", "correo@ejemplo.com", "04140000000"))

    conn.commit()
    conn.close()
    print("¡Base de datos con 80 registros generada exitosamente!")

if __name__ == "__main__":
    generar_datos_masivos()