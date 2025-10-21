import Pyro4

@Pyro4.expose
class Usuario:
    def __init__(self, id_usuario, nombre, email, password_hash):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.email = email
        self.password_hash = password_hash
        self.activo = True
    
    def autenticar(self, password):
        """Autentica al usuario verificando la contraseña"""
        # En un sistema real, se debería usar hash seguro
        return self.password_hash == hash(password)
    
    def obtener_info(self):
        """Obtiene información del usuario"""
        return {
            'id_usuario': self.id_usuario,
            'nombre': self.nombre,
            'email': self.email,
            'activo': self.activo
        }
    
    def actualizar_info(self, nombre=None, email=None):
        """Actualiza información del usuario"""
        if nombre:
            self.nombre = nombre
        if email:
            self.email = email
        return True
    
    def desactivar(self):
        """Desactiva la cuenta del usuario"""
        self.activo = False
        return True
