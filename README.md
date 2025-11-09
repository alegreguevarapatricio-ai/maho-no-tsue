# ============================================================
# INSTRUCCIONES PARA CREAR LA ESTRUCTURA DE ARCHIVOS:
# ============================================================
"""
Crea la siguiente estructura de carpetas y archivos:

maho_no_tsue/
│
├── config.py              (Copiar desde arriba hasta "# ===== estados.py")
├── estados.py             (Copiar la sección de estados.py)
├── main.py                (Copiar la sección final de main.py - ESTE ES EL ARCHIVO PRINCIPAL)
│
├── pantallas/
│   ├── __init__.py        (archivo vacío)
│   ├── inicio.py          (Copiar la sección pantallas/inicio.py)
│   ├── menu_principal.py  (Copiar la sección pantallas/menu_principal.py)
│   ├── menu_opciones.py   (Copiar la sección pantallas/menu_opciones.py)
│   ├── menu_ajustes.py    (Copiar la sección pantallas/menu_ajustes.py)
│   ├── menu_dificultad.py (Copiar la sección pantallas/menu_dificultad.py)
│   └── pantalla_generica.py (Copiar la sección pantallas/pantalla_generica.py)
│
└── juego/
    ├── __init__.py            (archivo vacío)
    ├── constantes_juego.py    (Copiar la sección juego/constantes_juego.py)
    ├── sistemas.py            (Copiar la sección juego/sistemas.py)
    ├── entidades.py           (Copiar la sección juego/entidades.py)
    └── juego_principal.py     (Copiar la sección juego/juego_principal.py)

Para ejecutar el juego:
    python main.py

CARACTERÍSTICAS IMPLEMENTADAS:
✓ Sistema de menús completo con navegación
✓ Pantalla de inicio con transición automática
✓ Menú principal con Nueva Partida y Opciones
✓ Menú de opciones con Ajustes, Instrucciones y Créditos
✓ Selección de dificultad (Fácil, Normal, Difícil)
✓ Juego completo con sistema de combate RPG
✓ Sistema de elementos con debilidades y resistencias
✓ Sistema de combos con multiplicadores
✓ Sistema de power-ups (Doble Daño, Regeneración, Mana Infinito, Crítico)
✓ Sistema de logros
✓ Partículas avanzadas con efectos visuales
✓ Integración completa entre menús y juego
✓ Sin caracteres japoneses (solo español)
✓ Código modular y fácil de mantener
"""

---

¡Absolutamente! Aquí tienes el `README.md` completo, detallado, y actualizado con el historial cronológico de todas las solicitudes, errores y resoluciones hasta la fecha, incluyendo los últimos problemas funcionales detectados.

---

# 📜 README.md: Maho no tsue: Minarai no boken

## 🌟 Resumen del Proyecto

Este proyecto es un juego de combate RPG basado en ritmo y mecanografía desarrollado con Pygame. El enfoque de esta fase fue implementar mejoras sustanciales en la **interfaz de usuario (UI)** y refactorizar la lógica de combate, además de corregir una larga serie de errores de importación, sintaxis y dependencia generados durante la implementación de nuevas pantallas de menú y refactorización de clases base.

---

## 🚀 Características Implementadas (Solicitud Inicial)

Los siguientes cambios se implementaron en la lógica del juego y la UI, según la solicitud original:

1.  **Combate sin Objetivo Forzado:** Se eliminó la necesidad de pre-seleccionar un enemigo. El hechizo se lanza directamente al presionar Enter, afectando al enemigo más cercano o al único enemigo presente.
2.  **Interfaz de Usuario (UI) Mejorada:**
    * Barras de **Vida (HP)** y **Maná (MP)** del jugador movidas al **lado izquierdo**.
    * Barras de **Experiencia (XP)** y **Combo** movidas al **lado derecho**.
    * Indicadores de **Daño, Crítico, y Daño Súper Efectivo** implementados como **textos flotantes dinámicos** que emergen de los enemigos.
3.  **Sistema de Texto Flotante:** Implementación de la clase `SistemaTextosFlotantes` en `juego/sistemas.py` para gestionar visualmente el feedback de combate.
4.  **Menú de Opciones Lógico:** Se reubicaron las pantallas de **Instrucciones** y **Créditos** dentro del **Menú de Opciones**.

---

## 💾 Archivos Modificados/Creados

| Archivo | Propósito del Cambio |
| :--- | :--- |
| `config.py` | Definición de nuevos colores (`NARANJA_COMBO`, etc.) y adición de fuentes faltantes (`FONT_TITULO_GRANDE`, `FONT_TITULO_MEDIANA`). |
| `juego/juego_principal.py` | Lógica de combate (eliminación de objetivo forzado) y nueva rutina de dibujo de UI. |
| `juego/sistemas.py` | Implementación de `SistemaTextosFlotantes` y corrección de la importación de `math`. |
| `main.py` | Lógica de navegación de estados, gestión de las nuevas pantallas de menú y manejo de eventos. |
| `pantallas/menu_opciones.py` | Adición de los botones `INSTRUCCIONES` y `CREDITOS`. |
| `pantallas/pantalla_generica.py` | Corrección de la firma del método `dibujar_fondo_generico` y `__init__` para permitir la herencia. **(Crucial)** |
| `pantallas/inicio.py` | Implementación de la lógica de eventos y corrección de la llamada al método de fondo. |
| `pantallas/menu_dificultad.py` | Corrección del constructor `__init__` para satisfacer la clase base `PantallaGenerica`. |
| `pantallas/instrucciones.py` | Creación del archivo y corrección del constructor. |
| `pantallas/creditos.py` | Creación del archivo, corrección de sintaxis y constructor. |

---

## 🐛 Historial de Errores y Resoluciones (Cronológico)

Esta sección documenta cada error de *runtime* encontrado y su solución:

| # | Error Reportado | Archivo/Causa | Resolución Aplicada |
| :--- | :--- | :--- | :--- |
| 1 | `NameError: name 'math' is not defined` | `juego/sistemas.py`. Uso de `math.cos/sin` sin importar el módulo. | Se añadió `import math` al inicio de **`juego/sistemas.py`**. |
| 2 | `NameError: name 'FONT_TITULO_GRANDE' is not defined` | `pantallas/inicio.py`. Fuente faltante en `config.py`. | Se añadió `FONT_TITULO_GRANDE` a **`config.py`**. |
| 3 | `NameError: name 'FONT_TITULO_MEDIANA' is not defined` | `pantallas/inicio.py`, `menu_dificultad.py`. Fuente faltante. | Se añadió `FONT_TITULO_MEDIANA` a **`config.py`**. |
| 4 | `ImportError: cannot import name 'menu_dificultad'` | `main.py`. Se intentaba importar la variable (`menu_dificultad`) en lugar de la clase (`MenuDificultad`). | Se corrigió la importación en **`main.py`** a `import MenuDificultad`. |
| 5 | `ImportError: cannot import name 'MenuDificultad'` | `pantallas/menu_dificultad.py`. La clase no estaba correctamente definida o exportada. | Se verificó y proporcionó el código completo de la clase `MenuDificultad`. |
| 6 | `ImportError: cannot import name 'PantallaCreditos'` | `pantallas/creditos.py`. La clase no estaba correctamente definida o exportada. | Se proporcionó el código completo de la clase `PantallaCreditos`. |
| 7 | `Statements must be separated by newlines or semicolons` | `pantallas/creditos.py`. Error de sintaxis: `from config import * class PantallaCreditos(...)`. | Se insertó un **salto de línea** entre la importación y la definición de la clase en **`pantallas/creditos.py`**. |
| 8 | `TypeError: PantallaGenerica.__init__() missing 1 required positional argument: 'titulo'` | Varias pantallas. La clase base `PantallaGenerica` ahora requiere un `titulo`. | Se modificaron los constructores `__init__` de **`menu_dificultad.py`**, **`creditos.py`**, e **`instrucciones.py`** para usar `super().__init__(titulo="...")`. |
| 9 | `AttributeError: 'PantallaInicio' object has no attribute 'dibujar_fondo_generico'` | `pantallas/inicio.py`. Llamada incorrecta al método de la clase padre. | Se corrigió la llamada en **`pantallas/inicio.py`** a `self.dibujar_fondo_generico(superficie)` y se verificó la firma del método en **`pantallas/pantalla_generica.py`**. |

---

## 🚧 Problemas Funcionales Actuales (Pendientes)

Los siguientes problemas fueron detectados en la última prueba de ejecución y requieren una corrección en el código:

1.  **Eventos Bloqueados en Menús:**
    * **Problema:** Los eventos de teclado (flechas, Enter) y ratón **no funcionan** en el **Menú Principal** y otros menús (Opciones, Dificultad, etc.). Esto sugiere un problema en la forma en que el método `actualizar` de estas clases procesa o consume los eventos.
    * **Acción Requerida:** Revisar el método `actualizar` en **`pantallas/menu_principal.py`** (y otros menús) para asegurar que el procesamiento de `pygame.KEYDOWN` y el retorno de estados sea correcto.

2.  **Color de Fondo Incorrecto:**
    * **Problema:** La pantalla inicial y otras pantallas de menú se dibujan en **NEGRO**, pero el diseño deseado es **BLANCO** (o un gris claro).
    * **Acción Requerida:** Revisar la función **`dibujar_fondo_generico(superficie)`** en **`pantallas/pantalla_generica.py`** para cambiar la línea de relleno de `superficie.fill(NEGRO)` a `superficie.fill(BLANCO)` (o `GRIS_CLARO`) para aplicar el cambio deseado a todas las pantallas.