# CAD: soportes de piloto y fusible, tapa de bornera

| Archivo | Qué es |
|---|---|
| `AC_mount_boceto.blend` | Boceto original de Gab (medidas reales de la tabla, bornera, piloto y fusible) |
| `AC_mount_v2.blend` | Modelo terminado. Colecciones: **Piezas**, **Referencia** (tabla, bornera, piloto, fusible, cable), **Cortes (ocultos)**, **Boceto original** (oculto) |
| `stl/` | STL listos para imprimir, ya orientados |
| `renders/` | Vistas renderizadas con Cycles |
| `plano_cotas.png` | Plano con las cotas principales |
| `scripts/` | Scripts que generan todo lo anterior a partir del boceto |

## Unidades y coordenadas

mm. Tabla con la cara superior en z = 17,5 y el canto en x = 130 (como en el boceto).

## Editar en Blender

Las piezas son no destructivas: cada una tiene un **Bevel** (0,6 mm, por pesos de bisel) y un **Boolean** que resta la colección de cortes correspondiente (`Cortes Soporte piloto`, etc.). Para cambiar un agujero, escalá o mové su objeto de corte; para cambiar la tapa, mové `Tapa · pata` / `Tapa · tornillo`.

## Imprimir (ABS)

- `soporte_piloto.stl`, `soporte_fusible.stl`: acostados de costado, **sin soportes**. La oreja queda resistente en la dirección en que trabaja.
- `tapa_bornera.stl`: parada, patas sobre la cama. El techo es un puente de ~50 mm; si sale feo, soporte solo desde la cama.
- ~8–10 g cada pieza. Perímetros ≥ 4.

Antes de imprimir: medir con calibre la rosca real del piloto y el diámetro del cable de entrada (el canal está pensado para Ø9). Atornillar los soportes **antes** de montar piloto y fusible (el tornillo A queda debajo del cuerpo). Del lado de la bornera opuesto a los soportes tienen que quedar ~10 mm libres para las patas de la tapa.

## Regenerar

Requiere Python 3.11+ con el módulo `bpy` (Blender 5.x: `pip install bpy`) y `matplotlib` para el plano.

```bash
cd cad/scripts
python build.py --src ../AC_mount_boceto.blend --out ../AC_mount_v2.blend
python check_export.py --f ../AC_mount_v2.blend --od ../stl      # verifica malla y choques, exporta STL
python render.py --f ../AC_mount_v2.blend --od ../renders --shots general,piloto,atras
python plano.py ../plano_cotas.png
```

`check_export.py` reporta como "contacto" las tuercas y bridas apoyadas en la oreja y el cable apretado en el canal: es esperado.
