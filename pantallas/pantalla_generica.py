 # ============================================================
# pantallas/pantalla_generica.py
"""
Clase base para todas las pantallas del juego (menús, inicio, etc.).
Contiene métodos comunes como dibujar el fondo.
"""
import pygame
from config import BLANCO, WIDTH, HEIGHT # Importar variables básicas

class PantallaGenerica:
    def __init__(self, titulo):
        # El título es ahora un argumento obligatorio que usamos para debug o lógica futura
        self.titulo = titulo 
        
    def dibujar_fondo_generico(self, superficie):
        """
        Método común para dibujar el fondo de las pantallas (color sólido).
        Debe ser llamado por las clases hijas.
        """
        # Rellenar la superficie con el color de fondo NEGRO
        superficie.fill(BLANCO)
        
        # Opcional: Dibujar un borde o algo común a todas las pantallas de menú
        # Esto asegura que el método exista en la instancia (self)

    def actualizar(self, eventos):
        """ Debe ser sobrescrito por las clases hijas. """
        return self.titulo
        
    def dibujar(self, superficie):
        """ Debe ser sobrescrito por las clases hijas. """
        self.dibujar_fondo_generico(superficie)
        # Aquí puedes dibujar algo común a todas las pantallas, si lo deseas