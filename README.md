# doble

Doble péndulo (masas y largos iguales, RK4, h=0,002): dos copias que empiezan a 1e-9 rad una de otra.

- `doble.py` — corre 30 s, imprime deriva de energía y cuándo se separan, y escribe `doble.svg` (puntas coloreadas por tiempo; la copia desplazada en rojo tenue; abajo, log10 de la separación).
- `doble.svg` — la figura.

Medido: deriva de energía relativa 1,2e-7; la separación crece como e^(1,1·t) entre 2 y 12 s y satura cerca de t≈19 s. Una primera versión tenía mal el denominador (2 en vez de 3) y el potencial; la deriva de 8 lo delató.
