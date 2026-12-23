# Trazabilidad: iteraciones previas, con números y descartes

Autor: Arturo Salvador Balderas Hernández · ORCID 0009-0002-9090-8778

Nada se borra. Lo supersedido se marca como tal, con el motivo. Todas las
corridas citadas son del 2026-12-23 salvo indicación; SPARC y Gaia en
Kaggle (notebooks privados) y la corrida canónica final en
`resultados/corrida-2026-12-23/`.

## 1. La pista $\kappa_g\Omega_\Lambda$ (ancla mixta, histórica)

- SPARC completo (175 galaxias, 3,391 puntos), forma ORIGEN
  $g_{bar}+\sqrt{g_{bar}a_{eff}}$, $a_{eff}=7.4112\times10^{-11}$
  ($\kappa_g$ con $H_0=70$ por $\Omega_\Lambda$ de Planck):
  χ²/punto **13.441**, contra 13.471 sin corregir ($\kappa_g/\sqrt2$) y
  13.433 del ajuste libre ($7.27\times10^{-11}$). Con $\Upsilon_{disk}=0.5$
  fijo: 42.144 contra 42.347 y 42.081 libre.
- Límites declarados entonces: ancla mixta mueve $a_{eff}$ ~4%; la mediana
  χ²_red por galaxia empeoró (3.101→3.138); el factor libre 0.6717 difiere
  de $\Omega_\Lambda=0.6847$ en 1.9%. La identidad
  $a_{eff}=cH_0\Omega_\Lambda/(2\pi)$ ya circulaba en literatura (Zenodo)
  y $2\pi a_0\approx cH_0$ es de Milgrom (1983): convergencia, no
  descubrimiento.
- **Estado:** pista histórica. No es la evidencia vigente.

## 2. Descartado: evolución $a_{eff}(z)=a_{eff}(0)/E(z)$

Predicción registrada con ancla Planck ($a_{eff}(0)=7.1317\times10^{-11}$,
ratios 0.558 a z=1) y contrastada k=0: BTFR de Übler et al. dio offset
−0.44 dex a z~0.9 y −0.27 dex a z~2.3, signo opuesto al predicho
(+0.227/+0.540 dex), brechas 0.67/0.81 dex contra presupuesto máximo de
sistemáticos 0.288 dex en cuadratura. **Formalmente descartada.** La
identidad $1/E(z)$ queda en Lean solo como álgebra, etiquetada.

## 3. Descartado: dependencia local con brillo superficial

Señal inicial α≈0.08–0.12; auditoría estricta: en 22 galaxias dominadas
por gas α=0.0124, IC95 [−0.05, 0.07], excluye 0.10. **Refutada** como
campo E/I limpio. La variación ~52% por SB con Υ libre fue artefacto del
Υ libre (con Υ fijo el cociente se invierte a 0.875).

## 4. Fase 1 — SPARC asintótico limpio (la escala que sobrevivió)

- f_gas≥0.5, $g_{bar}\le5\times10^{-11}$, β=0.50 fijo: N=84 galaxias,
  n=571, $a_{asym}=1.035\times10^{-10}$, IC95 [0.845, 1.303]×10⁻¹⁰.
  Excluye $7.13\times10^{-11}$; incluye $\kappa_g=1.042\times10^{-10}$ y
  RAR $1.20\times10^{-10}$.
- Con Q≤2 e Inc≥40°: N=62, $a_{asym}=1.052\times10^{-10}$ (~1% de
  $\kappa_g$).
- Descartados en la misma fase: β≈0.305 (sesgo OLS; WLS 0.475, ODR 0.947)
  y ρ(residuo RAR, V_flat)=0.490 (trampa algebraica; cayó a 0.258/0.085
  con controles).
- Datos: `MassModels_Lelli2016c.mrt`, 269,518 bytes, SHA-256
  `9108994b12cc401b94a1768beca61c53ec354779385c9c9cc571049f3043244c`.

## 5. Fase 2 — replicación en catálogo independiente: inconclusa

LITTLE THINGS: 23 galaxias nuevas tras deduplicar contra SPARC, pero la
fuente pública no trae $v_{gas}$/$v_{star}$ por radio: sin $g_{bar}$ no
hay $a_{asym}$ sin circularidad. DMR2001: solo N=2 galaxias útiles,
$a_{asym}=1.478\times10^{-10}$, IC95 [1.461, 2.046]×10⁻¹⁰, χ² 14.19
($\kappa_g$) / 13.08 (RAR) / 22.37 (Ω): **inconcluso por potencia**.
La escala SPARC quedó candidata de un solo catálogo; de ahí Fase 3.

## 6. Fase 3 — Gaia DR3 binarias anchas, v1 a v5

- **v1:** tope TAP 50,000 estrellas, 1,027 pares, exceso +22.3%
  IC95 [−1.6, +44.9] con ruwe<1.15: inconcluso.
- **v2:** 12 franjas RA, 405,837 estrellas, 13,872 pares, exceso +30.5%
  [+24.7, +37.7] (v<3v_N), +18.8% (v<2v_N). Sin `non_single_star` ni
  exclusión de tercera vecina: provisional.
- **v3:** con `non_single_star=0`, ruwe<1.15 y fuera 794 pares con tercera
  vecina: +19.8% [+13.0, +28.1]; plano por distancia (d<80: +20.9%;
  80–120: +17.8%; 120–150 pc: +20.4%); |b|>30°: +14.7%.
- **v4:** 6,225 pares con RV en ambas: |ΔRV|<3 km/s +16.2% [+9.3, +27.7];
  |ΔRV|<2 +17.5% [+10.2, +28.8]. El corte v/σ_v>5 infló a +30–52% por
  sesgo de selección: no confirma nada, solo descarta error pm como causa.
- **v5 (auditada):** 400,667 estrellas, 13,508 pares, 786 triples
  resueltas fuera, 6,125 con RV en ambas. σ_v2d/v_N<0.10: **+16.2%
  [+8.5, +23.0]**; |ΔRV|<2: **+17.8% [+9.6, +28.2]**; placebo de campo
  bruto ~1.9% (test) y ~0.1% (control) con conteo j≤i, ~3.8%/~0.2% sin
  esa restricción. Potencia: σ<0.05 (+11.2%) y cuádruple intersección
  N=159 (+11.4%) rozan cero en IC95.
- Defectos corregidos en el camino, declarados: placebo inicial
  dfp-contra-dfp (dejaba intactas las binarias reales); gráfica con IC95
  aproximado por N; JSON sin arreglo de bines. El paquete de cierre
  anterior documentaba cifras sin reproducirlas desde un solo script:
  ese es el defecto que este repositorio corrige.

## 7. Sintéticos: dos intentos que no sirven, y por qué

- Sin órbitas reales ni EFE: Newton +0.3%, Ω +42%, $\kappa_g$ +51%,
  RAR +55% contra +11–19% real: sobrepredice.
- Con órbitas muestreadas, triples dependientes de separación y EFE
  aproximado fuerte: Newton +3.8%, $\kappa_g$ +3.2%, RAR +4.2%, Ω +3.4%,
  base 0.562 contra ~0.60 real: subpredice y no separa modelos.
- Conclusión registrada: sin definir el EFE de la propuesta, el sintético
  ajusta el freno a mano. El pipeline canónico usa EFE aproximado
  $g_{ext}=1.8\times10^{-10}$ en la transición y lo declara.

## 8. Corrida canónica 2026-12-23 (este repositorio)

Un solo script (`codigo/origen_pipeline.py`), Gaia DR3 real: 388,224
estrellas tras preparación, **7,920 pares** aislados (selección más
estricta que v5). Exceso **+15.97% [IC95 +8.77, +22.93]**, N_ctrl=4,784,
N_test=651, base 0.5959. Placebo cruzado ±0.5°/±1.0°: fracción de azar
por bin ≤0.21%. Ajuste de distribución completa, $f_{triples}$ libre:
RAR ΔlnL=0 ($f$=0.245), $\kappa_g$ −4.06 (0.250), Ω −18.06 (0.260),
Newton −81.06 (0.280). Autoprueba de recuperación con $f$=0.15 inyectada:
4/4 modelos recuperados, pero $\kappa_g$↔RAR se separan solo por
ΔlnL≈0.8–1.0 al inyectar: la discriminación fina entre esas dos escalas
excede la potencia actual. SHA-256 de `pares.csv`:
`0295abc5bd62d08ee305b1ab53ba29756bb105e286cbbea845753142b2228386`.

## 9. Incidente de truncado TAP y corrección (mismo día)

Al ejecutar el notebook completo, el TAP síncrono de Gaia devolvió las
franjas RA 240 y 270 truncadas a 32,769 filas cada una, cuando el conteo
real verificado por `COUNT(*)` es 36,157 y 35,659 (los de la corrida
canónica). Con ese catálogo incompleto salieron 382,205 estrellas, 7,700
pares y exceso +17.3%: cifras **inválidas por descarga incompleta**, no
por el método. Corrección aplicada al pipeline y al notebook: cada franja
se acepta solo si el número de filas descargadas coincide exacto con su
`COUNT(*)` previo; si no, se reintenta y al final se declara error. La
corrida canónica se repitió con la verificación activa
(`corrida_verificada.log`): la franja 270 volvió a truncarse una vez
(32,769), el reintento la completó (35,659 verificadas) y las cifras se
reprodujeron: 388,224 estrellas, 7,920 pares, exceso +15.97% exacto,
recuperación 4/4. El IC95 y los ΔlnL movieron en la segunda cifra
(IC95 [+8.77, +22.93]; Newton −81.06, Ω −18.06, $\kappa_g$ −4.06)
porque el TAP devuelve las filas en orden variable y eso cambia los
sorteos bootstrap/sintéticos con semilla fija sobre arreglos reordenados.
Las cifras vigentes de este repositorio son las de la corrida verificada.
