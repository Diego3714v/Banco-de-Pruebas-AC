# Cableado

Referencia visual: `web/probador_foco_serie.html` (3D, cada cable aislable) y `web/cableado_banco.html` (paso a paso).

## Colores

| Color | Función |
|---|---|
| Marrón | Fase (antes de los focos) |
| Negro | Punto X (lo que sale de los focos) |
| Celeste | Neutro |
| Marrón con anillo rojo | Fase de salida (S2 → enchufe L) |
| Verde-amarillo | Tierra |

## Regleta de 3 polos

Cada polo une su borne del lado A con el del lado B. Máximo 2 cables por borne, siempre con puntera. Si un cable fino (piloto, módulo) comparte borne con uno de 1,5 mm², retorcerlos juntos y usar una puntera de 2,5 mm².

| Polo | Lado A | Lado B |
|---|---|---|
| **1 Fase** (después del fusible) | Salida de F1 · piloto verde | LP1 centro · S1 pata II (puente) |
| **2 Neutro** | Neutro de entrada · piloto verde | S1 pata I (test) |
| **3 X** | S1 común | LP1 rosca |

La tierra **no pasa por la regleta**: va directo del cable de entrada al borne T del enchufe (dejar el conductor verde-amarillo 25–30 cm más largo).

## Pasos

0. **Antes de empezar**: todo desenchufado, sin focos. Confirmar con téster qué pata de S1 cierra en cada posición (en la tecla de Gab: II cierra la pata de abajo, I la de arriba) y los pares de S2.
1. **Cable de entrada** por el prensacable. Neutro → polo 2 A. Fase → entrada del portafusible. Tierra → directo al enchufe.
2. **Fusible**: salida del portafusible → polo 1 A. Fusible cerámico lento T10A.
3. **Piloto verde**: una pata a polo 1 A, otra a polo 2 A (sin polaridad).
4. **Portafocos encadenados**: polo 1 B → LP1 centro → LP2 centro (marrón). Polo 3 B → LP1 rosca → LP2 rosca (negro).
5. **S1**: polo 1 B → pata **II** (puente). Polo 3 A → **común**. Polo 2 B → pata **I** (test).
6. **Módulo**: cables finos desde la entrada de tensión del módulo al común de S1 (X) y a la pata I de S1 (N), compartiendo el faston.
7. **Entradas de S2** (así está armado y así está en el 3D):
   - Común de S1 → **pasa por el toroide** → S2 polo 1 entrada.
   - Pata I de S1 → S2 polo 2 entrada.
   - ⚠️ `cableado_banco.html` todavía las dibuja saliendo de la regleta (polo 3 B y polo 2 B). Eléctricamente es lo mismo, pero el armado real es desde S1.
8. **Toroide → módulo**: los dos cables al conector de corriente (en alterna el orden no importa).
9. **Salida**: S2 polo 1 salida → enchufe L (marrón con anillo rojo). S2 polo 2 salida → enchufe N. Piloto rojo entre las dos salidas de S2.
10. **Tierra** → borne T del enchufe.
11. **Pruebas sin tensión** y **primer encendido**: ver [pruebas.md](pruebas.md).

## Para que quede prolijo

- Cortar a medida + 2–3 cm. Pelar 6–7 mm.
- Faston azul en la matriz azul de la HS-30J hasta que suelte el trinquete; tirar del cable para probar.
- Recorridos a 90°, agrupar con precintos o espiral, dejar un bucle de servicio en la consola.
- Termocontraíble sobre los fastons; etiquetar los cables.
- Medir cada tramo apenas se termina.
