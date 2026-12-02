# Bitácora

Fechas aproximadas, reconstruidas de la conversación con Claude (octubre 2026).

## 2026-10-01/02: idea y circuito

- Banco con dos focos en paralelo en serie con la línea, módulo V/A 300 V/100 A, botón para puentear los focos, interruptor de salida y modo test.
- Se elige una tecla de 3 posiciones (I-O-II) para puente/focos/test: con el puente activo, el test no puede hacer corto.
- Cable 3 × 1,5 "tipo taller", límite 10 A. Tecla bipolar para la salida.
- El voltímetro queda dentro del circuito limitado para ver la caída en los focos.
- Pilotos: verde (tensión) y rojo (salida). Esquemas para KiCad, simulación 3D, esquema normalizado.
- Se probó la alternativa "1 foco / 2 focos / pulsador" → **descartada**, se vuelve a la KCD3.
- Se agrega fusible **T10A lento cerámico** y el piloto verde pasa a ir después del fusible.
- Calculadora de focos; CFL y LED no sirven como limitador.

## 2026-10-02 al 10: maqueta a escala y consola

- Maqueta a escala en mm (`web/probador_escala.html`) con la consola paramétrica según el ángulo (25°).
- Consola impresa en ABS: primero tipo escuadra con paredes de 3 mm, después diseño propio de Gab con paredes de 2 mm.

## 2026-10-11: armado y cableado

- Fotos del armado (`fotos/armado/`).
- Compra de fusible y bornera. La regleta se reduce a **3 polos** por falta de espacio (portafocos encadenados, módulo desde S1, tierra directa).
- La simulación 3D se adapta al armado real, con cables coloreados por función y aislables uno por uno; cámara estilo Blender.

## 2026-10-12: depuración

- **Continuidad fase–neutro en II**: el modelo tenía las patas de S1 invertidas. En la KCD3 real, II (arriba) cierra la pata de abajo. Corregido en el 3D y en la guía. Lección: revisar primero el modelo.
- **"10 Ω en I"**: falsa alarma, se medía en la salida (en test hay corto intencional). En la ficha: O e II infinito, I 40 Ω. Lección: preguntar siempre dónde se midió.
- **10 Ω de fase a L del enchufe** (S1 II, S2 I): fastons viejos oxidados. Se compra crimpeadora **HS-30J** con kit de terminales y se usan **FDD2-250 azules**.

## 2026-10-15: terminación y soportes

- Llegó la crimpeadora: conexiones rehechas, ≈ 0 Ω. Consejos de cableado prolijo y largo del cable de alimentación (1,5–2 m).
- Boceto en Blender de soportes para piloto y fusible sobre el canto de la tabla y una tapa para la bornera (`cad/AC_mount_boceto.blend`).
- Modelo terminado (`cad/AC_mount_v2.blend`): oreja de 4 mm, pedestal bajado a 11 mm para la tuerca, prensacable para el cable de entrada, tornillos avellanados, bisel. La tapa queda removible con patas a los costados en la punta lejana de los soportes.

## 2026-11-06: carpeta de proyecto

- Todo lo hecho se junta en esta carpeta para subirlo a GitHub. Los `.blend`, STL y renders se regeneraron desde los scripts de `cad/scripts/` (mismos resultados que la versión de octubre).

## Pendientes

- [ ] Imprimir soportes y tapa. Antes: medir con calibre la rosca del piloto y el Ø del cable de entrada.
- [ ] Verificar que haya ~10 mm libres para las patas de la tapa del lado opuesto a los soportes.
- [ ] Etiqueta junto a S1: PUENTE (II, arriba) / FOCOS (O) / TEST (I, abajo).
- [ ] Actualizar `web/cableado_banco.html` para que las entradas de S2 salgan de S1 (como en el 3D y el armado real).
- [ ] Confirmar la medida real de la tabla: en el 3D figura 270 × 170 mm; en el boceto de Blender, 260 × 180 × 35 mm.
