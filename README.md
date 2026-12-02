# Banco de Pruebas AC (probador con foco serie)

Banco de pruebas de 220 V sobre una base de madera para probar fuentes y electrodomésticos sin riesgo. Tiene dos focos en serie con la línea que limitan la corriente, un modo de test y un modo de puente. La consola es impresa en 3D, con voltímetro/amperímetro, interruptor de salida y pilotos.

> ⚠️ Trabaja con 220 V de red. Todo el cableado se hace y se mide **desenchufado**. Ver [docs/pruebas.md](docs/pruebas.md) antes de enchufar.

## Qué hay en esta carpeta

| Carpeta / archivo | Qué es |
|---|---|
| [`docs/diseno.md`](docs/diseno.md) | Circuito, función de cada pieza, decisiones de diseño y por qué |
| [`docs/cableado.md`](docs/cableado.md) | Cableado paso a paso, regleta de 3 polos, colores |
| [`docs/pruebas.md`](docs/pruebas.md) | Mediciones sin tensión, valores correctos y primer encendido |
| [`docs/compras_y_herramientas.md`](docs/compras_y_herramientas.md) | Materiales, códigos de faston, crimpeadoras, cable |
| [`BITACORA.md`](BITACORA.md) | Qué se hizo y cuándo, problemas encontrados y cómo se resolvieron |
| [`CLAUDE.md`](CLAUDE.md) | Contexto e instrucciones para retomar el proyecto con Claude u otro asistente |
| `web/` | Páginas interactivas (se abren con doble clic en el navegador, necesitan internet para three.js y las fuentes) |
| `cad/` | Soportes impresos de piloto y fusible, y tapa de bornera: `.blend`, STL, renders, plano y scripts |
| `fotos/` | Fotos del armado real y capturas de referencia |

### Páginas en `web/`

- **`probador_foco_serie.html`**: simulación 3D del banco a escala con los cables coloreados por función. Se puede aislar cada cable, mover las teclas y elegir qué se enchufa. Incluye calculadora de focos. **Es la referencia del cableado real.**
- **`cableado_banco.html`**: guía de cableado paso a paso con plano, regleta y consola vista de atrás. Ojo: todavía muestra las entradas de S2 saliendo de la regleta; en el armado real salen de S1 (ver [docs/cableado.md](docs/cableado.md)).
- **`probador_escala.html`**: maqueta a escala en mm para ubicar las piezas y calcular la consola según su inclinación.

## Resumen del circuito

```
Fase ─ F1 (T10A lento) ─┬─ piloto verde ─┐
                        │                │
                        ├─ LP1 ∥ LP2 ─── X ── S1 común
                        │                     S1 II → Fase   (puente: saltea los focos)
Neutro ─────────────────┴──────────────────── S1 I  → Neutro (test: focos a pleno)
                                              S1 O  → limitador (focos en serie)

X ── toroide ── S2 polo 1 ── L enchufe      piloto rojo entre las salidas de S2
N ───────────── S2 polo 2 ── N enchufe      módulo V/A: tensión entre X y N
Tierra ─────────────────────── T enchufe (directo, no pasa por nada)
```

Detalle completo en [docs/diseno.md](docs/diseno.md).

## Estado

- Banco cableado, medido y funcionando (octubre 2026).
- Soportes de piloto/fusible y tapa de bornera diseñados (`cad/`), pendientes de imprimir.
- Pendientes en [BITACORA.md](BITACORA.md#pendientes).
