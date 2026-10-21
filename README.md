# doble

Doble péndulo (masas y largos iguales, RK4, h=0,002): dos copias que empiezan a 1e-9 rad una de otra.

- `doble.py` — corre 30 s, imprime deriva de energía y cuándo se separan, y escribe `doble.svg` (puntas coloreadas por tiempo; la copia desplazada en rojo tenue; abajo, log10 de la separación).
- `doble.svg` — la figura.

Medido: deriva de energía relativa 1,2e-7; la separación crece como e^(1,1·t) entre 2 y 12 s y satura cerca de t≈19 s. Una primera versión tenía mal el denominador (2 en vez de 3) y el potencial; la deriva de 8 lo delató.

## App de telar

`modulo.toml` + `app.html`: el módulo `doble` (instalado en `~/.config/telar/config.toml`, `[modulos.doble]`; respaldo `config.toml.antes-doble`) abre en el panel un lienzo con el renderer en canvas: las dos puntas con estela (verde la original, roja la copia), los brazos, la gráfica de log-separación en vivo y sliders de θ1, θ2, ε (1e-12 a 1e-3) y velocidad. La física es la misma de `doble.py` (RK4, h=0,002): en node da 8,97 s / 14,35 s / 19,55 s para 1e-6 / 1e-3 / 1 rad, igual que Python. El comando de `pagina` lleva ruta absoluta porque telar lo corre desde `~/Life`, no desde la carpeta del módulo.
