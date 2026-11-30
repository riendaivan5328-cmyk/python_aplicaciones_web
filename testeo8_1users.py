usuarios= {
"Lev": "lev@gmail.com",
"Ivan": "rienda67@gmail.com",
"Juan": "juan@gmail.com",
"Pedro": "pedro@gmail.com",
"Maria": "maria@gmail.com",
"Ana": "ana@gmail.com",
"Luis": "luis@gmail.com",
"Sofia": "sofia@gmail.com",
"Carlos": "carlos@gmail.com",
"Lucia": "lucia@gmail.com",
}


def obtener_nombre(email):
    for name, user_email in usuarios.items():
        if user_email.lower() == email.lower().strip():
            return name
    return "correo no encontrado"


def obtener_email(name):
    nombre_buscado = name.lower().strip()
    for user_name, user_email in usuarios.items():
            if user_name.lower() == nombre_buscado:
                return user_email
    return "usuario no encontrado"