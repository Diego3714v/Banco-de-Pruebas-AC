# CLAUDE.md: contexto para retomar el proyecto

Proyecto personal de Gab: banco de pruebas de 220 V con foco serie. Idioma: **español rioplatense**. Unidades: **mm** (las páginas 3D usan cm).

## Leer primero

1. `README.md`: qué hay y dónde.
2. `docs/diseno.md`: circuito y decisiones (no reabrir las descartadas sin que Gab lo pida).
3. `BITACORA.md`: historia y **pendientes**. Agregar una entrada con fecha al terminar cada sesión.

## Fuentes de verdad

- Circuito y cableado real: `web/probador_foco_serie.html` + `docs/cableado.md`.
  `web/cableado_banco.html` tiene un desfase conocido (entradas de S2 desde la regleta en vez de desde S1).
- Piezas impresas: `cad/scripts/build.py` genera `cad/AC_mount_v2.blend` desde `cad/AC_mount_boceto.blend`. Si se cambia una medida, cambiarla en el script y regenerar (ver `cad/README.md`), no solo en el .blend.

## Datos que ya se confirmaron con el téster (no cambiar sin nueva medición)

- KCD3 de S1: **II (arriba) cierra la pata de abajo; I (abajo) cierra la de arriba**. Común = X.
- S1 en I = corto intencional de la salida: en la salida se mide ~0 Ω y es correcto.
- En la ficha, fase–neutro: O e II infinito, I ~40 Ω con focos.

## Cómo trabajar con Gab

- Prefiere ver diseños, cotas y visuales para modelar él mismo en Blender; cuando pide "un modelo bien hecho", entregar el .blend no destructivo y los STL.
- Imprime en **ABS**. Pensar la orientación de impresión al diseñar (evitar soportes).
- Ante una medición rara: **preguntar dónde midió** (ficha / salida / borne) antes de diagnosticar.
- Si algo no coincide con lo real, revisar primero el modelo propio: ya hubo un error de patas invertidas en el 3D.
- Seguridad: todo cableado y medición con la ficha desenchufada; nunca sugerir puentear el fusible ni usar focos LED/CFL como limitador.

## Convenciones

- Colores: marrón = fase, negro = punto X, celeste = neutro, marrón con anillo rojo = fase de salida, verde-amarillo = tierra.
- Regleta: polo 1 F, polo 2 N, polo 3 X; lados A y B; máx. 2 cables por borne con puntera.
- Faston: FDD2-250 azul. Crimpeadora HS-30J (preaislados) y HSC8 6-4A (punteras).
