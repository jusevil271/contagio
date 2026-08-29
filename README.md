# CONTAGIO

Simulación de agentes para el bloque de Ciencia de Datos, Simulación e Inteligencia Artificial de 1º de Bachillerato de CDYPC (IES Monterroso, Estepona) — saberes `CDPC.1.B.2` y `CDPC.1.B.3` (Orden de 30 de mayo de 2023, BOJA núm. 104).

## Qué es

Dos redes idénticas, misma semilla de arranque: en una se difunde una historia verdadera, en la otra un bulo con la misma ventaja de viralidad que ha medido la investigación real (Vosoughi, Roy & Aral, *Science*, 2018). El alumnado ve por qué gana la mentira sin que nadie mienta a propósito en el código.

Los nodos solo tienen un estado abstracto — "ha compartido la Historia A" o "ha compartido la Historia B" — nunca un titular generado, real o inventado. El fenómeno que se enseña es estructural (por qué se difunde), no un ejercicio de fact-checking sobre un caso concreto.

## Cómo funciona (Paso 1 — contagio simple)

- 200 nodos, grado medio 6, agrupados en 10 comunidades para el extremo "burbujas" del control de tipo de red.
- Multiplicador de viralidad del bulo por defecto: **1,7×**, anclado al 70% más de probabilidad de compartirse que midieron Vosoughi et al. (2018).
- Contagio simple: cada nodo, al informarse, intenta contagiar a cada vecino no informado una única vez.
- El resultado se verificó con una simulación propia antes de construir la interfaz: con contagio simple, una red en burbujas reduce el alcance total tanto de la verdad como del bulo frente a una red aleatoria con el mismo número de nodos y conexiones.

Todo corre en local: un único `static/index.html` con Canvas 2D y JavaScript puro (sin librerías), servido por un FastAPI mínimo. Sin base de datos, sin datos de alumnado ni del centro — los nodos son completamente abstractos.

## Cómo ejecutarlo

```bash
pip install fastapi uvicorn
python main.py
```

Y abrir `http://127.0.0.1:8022` en el navegador.

## Estructura

```
main.py            # servidor FastAPI mínimo, solo localhost
static/index.html   # toda la simulación: red, layout, contagio, gráfica, controles
```

## Próximos pasos

- Paso 2 — contagio con refuerzo (Centola & Macy, 2007; Centola, 2010): un interruptor de "modo creencia" para ver por qué las burbujas sí aceleran la propagación de una creencia, al contrario que con contagio simple.
- Paso 3 — puente de exportación a [METIS](../) (predicción con regresión lineal sobre las curvas de informados).
- Paso 4 — ficha del modelo para portfolio.

## Fuentes

- Vosoughi, S., Roy, D. & Aral, S. (2018). "The spread of true and false news online". *Science*, 359(6380), 1146-1151.
- Granovetter, M. (1973). "The Strength of Weak Ties".
- Centola, D. & Macy, M. (2007). "Complex Contagions and the Weakness of Long Ties".
- Centola, D. (2010). "The Spread of Behavior in an Online Social Network Experiment". *Science*, 329(5996), 1194-1197.
- Stonedahl, F. & Wilensky, U. (2008). NetLogo "Virus on a Network" — patrón de arquitectura consultado, código no reutilizado.

## Proyectos hermanos

CONTAGIO forma parte de una familia de simulaciones del mismo bloque curricular: PINSAPIA, METIS, CENTINELA y BIOTOPO.

---

Proyecto educativo del IES Monterroso (Estepona). Uso libre con fines educativos.

