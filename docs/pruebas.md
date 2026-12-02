# Pruebas y mediciones

## Dónde medir

Siempre aclarar **dónde** se mide. "En la ficha" = en las patas de la ficha macho del cable de entrada (fase, neutro, tierra). "En la salida" = en el enchufe hembra del banco.

## Sin tensión (téster en Ω, ficha desenchufada, focos puestos, nada enchufado)

### Entre fase y neutro de la ficha, con S2 en O

| S1 | Correcto | Por qué |
|---|---|---|
| O | infinito (abierto) | nada une fase con neutro |
| I (test) | **~40 Ω** con focos (infinito sin focos) | los focos en frío quedan entre fase y neutro |
| II (puente) | infinito | X va a fase, pero no hay carga |

Si en alguna posición da **casi 0 Ω**, hay un error: no enchufar.

### Fase de la ficha → L del enchufe (S2 en I)

| S1 | Correcto |
|---|---|
| II | ≈ 0 Ω |
| O | la resistencia de los focos |

Con S2 en O, fase→L y neutro→N quedan abiertos.

### Tierra

- Tierra de la ficha → T del enchufe: ≈ 0 Ω.
- Tierra contra fase o neutro: abierto en todas las posiciones.

### Normal que confunde

- **En la salida, con S1 en I, se mide ~0 Ω entre L y N**: es el corto intencional del test, no una falla.

## Primer encendido

1. S1 en O, S2 en O, nada enchufado. Enchufar: prende el **verde** y el módulo marca ~220 V y 0 A.
2. S1 en **I**: los focos prenden a pleno y el display del módulo se apaga (X = N). Volver a O.
3. S2 en I: prende el **rojo**, el módulo sigue en ~220 V.
4. Enchufar algo chico (un cargador): los focos apenas brillan y el módulo marca la corriente. Recién después probar II.

## Valores medidos en el banco real (octubre 2026)

- Ficha, fase–neutro: O e II infinito; I 40 Ω con focos, infinito sin focos. ✅
- S1 en II y S2 en I: fase → L ≈ 0 Ω. ✅ (antes daba 10 Ω por fastons viejos oxidados; se rehicieron con la HS-30J)
- S1 en O y S2 en I: fase → L = resistencia de los focos. ✅
- Tierra ficha → enchufe ≈ 0 Ω, abierta a fase y neutro. ✅
