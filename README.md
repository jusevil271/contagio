# CONTAGIO

Simulación de agentes para el bloque de Ciencia de Datos, Simulación e Inteligencia Artificial de 1º de Bachillerato de CDYPC (IES Monterroso, Estepona) — saberes `CDPC.1.B.2` y `CDPC.1.B.3` (Orden de 30 de mayo de 2023, BOJA núm. 104).

## Qué es

Dos redes idénticas, misma semilla de arranque: en una se difunde una historia verdadera, en la otra un bulo con la misma ventaja de viralidad que ha medido la investigación real (Vosoughi, Roy & Aral, *Science*, 2018). El alumnado ve por qué gana la mentira sin que nadie mienta a propósito en el código.

Los nodos solo tienen un estado abstracto — "ha compartido la Historia A" o "ha compartido la Historia B" — nunca un titular generado, real o inventado. El fenómeno que se enseña es estructural (por qué se difunde), no un ejercicio de fact-checking sobre un caso concreto.

## Cómo funciona

- 200 nodos, grado medio 6, agrupados en 10 comunidades para el extremo "burbujas" del control de tipo de red.
- **Paso 1 — contagio simple:** cada nodo, al informarse, intenta contagiar a cada vecino no informado una única vez. Multiplicador de viralidad del bulo por defecto: **1,7×**, anclado al 70% más de probabilidad de compartirse que midieron Vosoughi et al. (2018). Verificado con una simulación propia: con contagio simple, una red en burbujas reduce el alcance total tanto de la verdad como del bulo frente a una red aleatoria con el mismo número de nodos y conexiones.
- **Paso 2 — contagio con refuerzo** (interruptor "Modo de contagio"): un nodo necesita al menos 2 vecinos ya informados, y solo tiene una oportunidad de contagiarse cada vez que se informa un vecino nuevo suyo — así el multiplicador sigue importando aunque la simulación corra mucho tiempo (Centola & Macy, 2007; Centola, 2010). Verificado: aquí las burbujas no aumentan el alcance total, pero sí saturan casi por completo (60-95%) la burbuja de origen — la firma de una cámara de eco.
- **Paso 3 — exportar a METIS:** botón "⬇ Exportar CSV" que descarga la partida (paso, informados_verdad, informados_bulo) con el mismo patrón de BIOTOPO (Blob + enlace temporal, sin endpoints nuevos), para subirla a [METIS](../) y comprobar por qué una recta falla al predecir una curva en forma de S.
- **Paso 5 — sesgo del algoritmo** (mando "Sesgo del algoritmo"): un segundo multiplicador, aplicado solo al bulo, que se suma multiplicativamente al de viralidad. A diferencia de este último, **no está anclado a ningún dato citado** — está en 0 por defecto para no alterar nada de lo ya verificado, y sirve para explorar qué pasaría si, además de que la gente comparta más un bulo, un algoritmo de recomendación lo empujara todavía más (saber `CDPC.1.B.3`, transparencia y sesgo algorítmico).
- **Paso 4 — ficha del modelo** (botón "🖨 Ficha del modelo"): genera, con `window.print()`, una hoja para portfolio con la tabla de reglas, los parámetros exactos de la partida (incluida la semilla, para poder reproducirla) y las cuatro razones de Centola (legitimidad, credibilidad, contagio emocional, coordinación) por las que una creencia necesita refuerzo.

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
