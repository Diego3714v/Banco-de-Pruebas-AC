# Diseño del banco

## Idea

Probar aparatos de 220 V que pueden tener un corto o una falla (fuentes switching, TV, cargadores) sin hacer saltar la térmica ni romper más cosas. Dos focos incandescentes en serie con la línea limitan la corriente: si el aparato está sano, los focos casi no brillan; si tiene un corto, los focos prenden a pleno y la corriente queda limitada a lo que consumen los focos.

## Componentes

| Ref. | Pieza | Notas |
|---|---|---|
| F1 | Fusible 5×20 cerámico **lento T10A** en portafusible de panel (rosca 12 mm) | En la fase, a la entrada. Protege el cable de 1,5 mm². Lento para tolerar el arranque en frío de los focos |
| LP1, LP2 | Dos portafocos E27 con focos **incandescentes o halógenos** en paralelo | En serie con la línea, entre la fase (después del fusible) y el punto X |
| S1 | Tecla **KCD3 de 3 patas, I-O-II** (ON-OFF-ON), fija en las 3 posiciones | Común = punto X. Elige puente / limitador / test |
| S2 | Tecla **bipolar** | Corta fase y neutro de la salida |
| Módulo | Voltímetro/amperímetro AC **300 V / 100 A**, display rojo (V) y verde (A), con toroide | Mide tensión entre X y N; corriente con el toroide en la fase de salida |
| Piloto verde | Piloto 220 V | Después del fusible: "el banco tiene tensión y el fusible está sano" |
| Piloto rojo | Piloto 220 V, rosca ~10 mm | Entre las dos salidas de S2: "hay tensión en el enchufe" |
| Regleta | Bornera de **3 polos**: 1 Fase, 2 Neutro, 3 X | Lado A y lado B por polo. Máx. 2 cables por borne, con puntera |
| Enchufe | Toma hembra con tierra (tipo Richi) | L, N y T |
| Consola | Impresa en ABS, diseño propio, paredes de 2 mm | Inclinada (~25° estudiado en la maqueta a escala) |

## Las tres posiciones de S1

- **O, focos (limitador)**: X no está unido a nada. La corriente del aparato pasa por los focos. Es la posición normal de prueba.
- **II, puente**: une X con la fase y saltea los focos. El aparato recibe 220 V completos. Usar solo cuando ya se sabe que el aparato está sano.
- **I, test**: une X con neutro. Pone los focos directamente entre fase y neutro, a pleno. Sirve para comprobar que los focos y el fusible andan. **Es un corto intencional a la salida**: con S1 en I, entre los bornes de salida se mide ~0 Ω, y es normal.

> En la tecla KCD3 de Gab, **cada posición cierra la pata del extremo opuesto**: II (arriba) cierra la pata de abajo (pata 1) e I (abajo) cierra la de arriba. Comprobado con téster. Conviene poner una etiqueta junto a S1 con PUENTE / FOCOS / TEST.

## Medición

- El módulo toma tensión entre **X (común de S1)** y **N (pata I de S1)**. Así se ve cuánta tensión le llega realmente al aparato y cuánta cae en los focos. El display se apaga por debajo de unos 80 V; es normal en test (X = N → 0 V).
- El **toroide** abraza solo el cable que va de X a S2 polo 1, así mide únicamente la corriente de la carga (no la del test ni la del piloto).

## Focos: cuánta corriente dejan pasar

- Corriente máxima (salida en corto) = W totales ÷ 220. Ejemplo: 2 × 100 W = 200 W → ~0,9 A.
- En frío, dos focos de 100 W en paralelo miden unos **15–40 Ω** (el filamento frío tiene mucha menos resistencia que caliente). Por eso en test con la ficha se miden ~40 Ω.
- **Los de bajo consumo (CFL) y los LED no sirven**: no se comportan como resistencia.
- Con halógenos usar el wattaje real impreso, no el "equivalente".
- La calculadora está en `web/probador_foco_serie.html`.

## Decisiones tomadas (y descartadas)

- **Regleta reducida a 3 polos** por falta de espacio: los portafocos se encadenan entre sí (centro con centro, rosca con rosca) y el módulo toma la tensión de las patas de S1. La tierra va directo del cable de entrada al enchufe.
- **S2 se alimenta desde S1** con dos puentes: común de S1 → toroide → S2 polo 1, y pata I de S1 → S2 polo 2.
- Se probó una alternativa "1 foco / 2 focos / pulsador" y **se descartó**: se volvió al diseño con la KCD3 + fusible.
- El voltímetro va **dentro** del circuito limitado (no antes de los focos) para ver la caída de tensión.
- Cable interno de **1,5 mm²** (2,5 era demasiado grueso para los terminales y no hace falta con 10 A).
- Piloto verde **después** del fusible para que también indique fusible quemado.

## Soportes impresos (cad/)

Soporte de piloto, soporte de fusible y tapa de la bornera, para montar sobre el canto de la tabla. Diseño a partir del boceto de Gab (`cad/AC_mount_boceto.blend`), con medidas reales:

- Portafusible: rosca 12 mm, 28 mm de cuerpo detrás del panel. Piloto: rosca algo menor a 10 mm, 30 mm detrás del panel.
- Oreja de 4 mm, agujeros Ø12,4 (fusible) y Ø10,2 (piloto) con chaflán, centro a 23 mm sobre la tabla.
- Pedestal de 11 mm detrás de la oreja para que entren la tuerca y la arandela.
- Pestaña de 4 × 20 mm que abraza el canto de la tabla, con tornillo horizontal (C) y uno vertical en la pestaña interior (A). Tornillos para madera Ø3,5 × 16 cabeza fresada.
- El soporte del piloto lleva un **canal prensacable** para el cable de entrada Ø9 (9,2 × 8 mm, aprieta ~1 mm, con dos dientes).
- Tapa de bornera en U (ancho 23, 3 mm de luz por lado, 22 mm libres de alto) con **patas a los costados en la punta lejana de los soportes**, para poder sacarla con todo montado.
- Impresión: soportes acostados de costado (sin soportes de impresión); tapa parada.

Ver `cad/README.md` y `cad/plano_cotas.png`.
