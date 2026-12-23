# Definiciones canónicas y estado de cada número

Autor: Arturo Salvador Balderas Hernández · ORCID 0009-0002-9090-8778

Regla de este documento: cada número lleva su origen. **Derivado** = sale
por álgebra de definiciones. **Postulado** = se asume, no se demuestra.
**Medido** = sale de datos reales con el procedimiento citado.
**Literatura** = valor publicado por otros, usado como control.

## Constantes canónicas (única ancla vigente)

| Cantidad | Valor | Origen |
|---|---|---|
| $c$ | 299 792 458 m/s | Definición SI |
| $H_0$ | 67.36 km/s/Mpc | Literatura: Planck. **Ancla única** desde 2026-12-23 |
| $\Omega_\Lambda$ | 0.6847 | Literatura: Planck |
| $\kappa_g = cH_0/(2\pi)$ | $1.041579\times10^{-10}$ m/s² | Derivado (álgebra) de $c$ y $H_0$; la *identificación* con la escala dinámica es el postulado a contrastar |
| $\kappa_g\Omega_\Lambda$ | $7.131694\times10^{-11}$ m/s² | Derivado; variante competidora, hoy desfavorecida |
| $a_0$ RAR | $1.20\times10^{-10}$ m/s² | Literatura: McGaugh et al., ajuste empírico a SPARC. Control, no propuesta |
| $a_{asym}$ SPARC limpio | $1.052\times10^{-10}$ m/s² | Medido: Fase 1, f_gas≥0.5, Q≤2, Inc≥40°, N=62 galaxias |
| $g$ (acoplamiento E–I) | 0.031688 | Medido del puente cosmológico; **no derivado** de la acción. No entra en este contraste |

En el código las candidatas se redondean a `1.0416e-10`, `7.1317e-11` y
`1.2e-10`; el redondeo es 0.002% y no mueve ningún resultado.

## La incoherencia histórica de ancla, y su resolución

En iteraciones del 2026-12-23 se mezclaron dos anclas: $\kappa_g$ calculado
con $H_0=70$ da $1.0824\times10^{-10}$ y $\kappa_g\Omega_\Lambda =
7.4112\times10^{-11}$; con $H_0=67.36$ da $1.0416\times10^{-10}$ y
$7.1317\times10^{-11}$. El ancla mueve la escala ~4%, más que algunas
mejoras medidas, así que mezclarlas invalidaba comparaciones finas.

Resolución vigente: **una sola ancla, Planck $H_0=67.36$**, fijada antes de
los contrastes de Fase 1–3. Los números históricos con $H_0=70$
(7.4112×10⁻¹¹, χ²/punto 13.441 en SPARC completo) quedan en
`TRAZABILIDAD.md` marcados como de ancla mixta: sirven como pista
histórica, no como evidencia vigente.

## Dos formas funcionales que no deben confundirse

1. **Forma RAR (McGaugh)**, usada en el ajuste Gaia:
   $g_{obs} = g_{bar}\,/\,(1-e^{-\sqrt{g_{bar}/a_0}})$.
   A baja aceleración, $g_{obs}\to\sqrt{g_{bar}a_0}$.
2. **Forma ORIGEN**, usada en el SPARC completo histórico:
   $g_{obs} = g_{bar} + \sqrt{g_{bar}\,a_{eff}}$.
   A baja aceleración, $g_{obs}\to\sqrt{g_{bar}a_{eff}}$.

Ambas comparten el límite asintótico $\sqrt{g\cdot\text{escala}}$, por eso
la escala asintótica $a_{asym}$ de SPARC limpio y el $a_0$ del ajuste Gaia
hablan del mismo parámetro. Pero la transición intermedia difiere, y
meter el número de una forma en la otra no prueba ninguna de las dos.
Tensión abierta y declarada: el SPARC completo con forma ORIGEN prefirió
$a_{eff}\approx7.4\times10^{-11}$ (ancla mixta, Υ libre), mientras el
régimen asintótico limpio excluye $7.13\times10^{-11}$. Resolver esa
tensión exige un solo ajuste, una sola forma y una sola ancla sobre los
mismos datos; queda como trabajo pendiente explícito, no escondido.

## Qué mide Gaia aquí

$\tilde{v} = v_{2D}/v_N(s)$, con $v_N=\sqrt{GM/s}$ y $g_N=GM/s^2$, de modo
que $v_N^2/s=g_N$ (identidad probada en Lean). Control newtoniano:
$g_N>10^{-8.5}$ m/s². Prueba: $g_N<10^{-9.8}$ m/s². El exceso es el
cociente de medianas menos uno, con bootstrap por pares; como la selección
exige exactamente una compañera por estrella, los pares son disjuntos y el
bootstrap por pares es bootstrap por sistemas independientes.

## Lo que no está definido (huecos de la propuesta)

- **Efecto de campo externo (EFE):** la propuesta no dice si el campo
  galáctico ($\sim1.8\times10^{-10}$ m/s²) frena la transición ni con qué
  forma. Sin eso, el exceso predicho en binarias va de ~+4% a ~+50% según
  el sintético. Es el hueco físico principal.
- **Derivación:** $\kappa_g=cH_0/(2\pi)$ es la coincidencia de Milgrom
  (1983). Nadie la ha derivado de E/I; $g$ sigue sin derivarse y la
  simetría E↔I exacta protege $g=0$. Lo defendible hoy es la escala fija
  falsable, no una derivación.
- **Masas y perspectiva:** masas desde magnitud absoluta con relación
  masa–luminosidad simple; sin corrección de perspectiva ni covarianzas
  completas de movimiento propio en el pipeline canónico.
