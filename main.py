# ============================================================
# main.py
import pygame
import sys
import time

# Importar configuraciones globales
from config import *

# --- Importación de todas las Pantallas ---
# Se recomienda usar importaciones completas para claridad y evitar conflictos
from pantallas.inicio import PantallaInicio
from pantallas.menu_principal import MenuPrincipal
from pantallas.menu_opciones import MenuOpciones
from pantallas.menu_dificultad import MenuDificultad # <--- IMPORTACIÓN CORREGIDA
from pantallas.menu_ajustes import MenuAjustes
from pantallas.instrucciones import PantallaInstrucciones 
from pantallas.creditos import PantallaCreditos
# El juego principal se importa solo cuando es necesario (dentro de main)
# from juego.juego_principal import JuegoMagia 

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITULO_JUEGO)
    clock = pygame.time.Clock()

    # --- Inicialización de Pantallas ---
    pantalla_inicio = PantallaInicio()
    menu_principal = MenuPrincipal()
    menu_opciones = MenuOpciones()
    menu_dificultad = MenuDificultad() # <--- INICIALIZACIÓN CORRECTA
    menu_ajustes = MenuAjustes()
    pantalla_instrucciones = PantallaInstrucciones() 
    pantalla_creditos = PantallaCreditos()
    
    # Variables de estado
    estado_actual = "INICIO"
    juego_principal = None

    # Bucle principal del juego
    running = True
    while running:
        eventos = pygame.event.get()
        for evento in eventos:
            if evento.type == pygame.QUIT:
                running = False
            
            # Manejo global de ESC para volver (Lógica de Navegación)
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                if estado_actual in ["MENU_AJUSTES", "MENU_DIFICULTAD", "INSTRUCCIONES", "CREDITOS"]:
                    estado_actual = "MENU_OPCIONES"
                elif estado_actual == "MENU_OPCIONES":
                    estado_actual = "MENU_PRINCIPAL"
                elif estado_actual == "JUEGO":
                    # Pausa o vuelve al menú principal
                    estado_actual = "MENU_PRINCIPAL" 
        
        # Lógica de actualización y dibujo
        nuevo_estado = estado_actual

        if estado_actual == "INICIO":
            nuevo_estado = pantalla_inicio.actualizar(eventos)
            pantalla_inicio.dibujar(screen)
        
        elif estado_actual == "MENU_PRINCIPAL":
            nuevo_estado = menu_principal.actualizar(eventos)
            menu_principal.dibujar(screen)
        
        elif estado_actual == "MENU_OPCIONES":
            nuevo_estado = menu_opciones.actualizar(eventos, estado_juego=None)
            menu_opciones.dibujar(screen)
        
        elif estado_actual == "MENU_DIFICULTAD":
            dificultad = menu_dificultad.actualizar(eventos)
            
            if dificultad in ["FACIL", "NORMAL", "DIFICIL"]:
                # Importación dentro del scope si no se usa siempre
                from juego.juego_principal import JuegoMagia 
                juego_principal = JuegoMagia(dificultad)
                nuevo_estado = "JUEGO"
            else:
                nuevo_estado = dificultad 
            
            menu_dificultad.dibujar(screen)
        
        elif estado_actual == "MENU_AJUSTES":
            nuevo_estado = menu_ajustes.actualizar(eventos)
            menu_ajustes.dibujar(screen)
        
        elif estado_actual == "INSTRUCCIONES":
            nuevo_estado = pantalla_instrucciones.actualizar(eventos)
            pantalla_instrucciones.dibujar(screen)
        
        elif estado_actual == "CREDITOS":
            nuevo_estado = pantalla_creditos.actualizar(eventos)
            pantalla_creditos.dibujar(screen)

        elif estado_actual == "JUEGO":
            if juego_principal:
                juego_principal.actualizar(eventos)
                juego_principal.dibujar(screen)
                
                if juego_principal.estado == "game_over":
                    pass 

        # --- Actualización del estado ---
        if nuevo_estado and nuevo_estado != estado_actual:
            estado_actual = nuevo_estado
        
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()