# ORIGEN-κg: una escala de aceleración falsable, contrastada en SPARC y Gaia DR3

**Autor:** Arturo Salvador Balderas Hernández · ORCID [0009-0002-9090-8778](https://orcid.org/0009-0002-9090-8778)

## Qué se afirma, en una frase

Que la dinámica a muy baja aceleración se organiza alrededor de una escala
fija, sin ajustar a los datos que la contrastan:

$$\kappa_g = \frac{c\,H_0}{2\pi} = 1.041579\times10^{-10}\ \mathrm{m/s^2}$$

con el ancla cosmológica de Planck $H_0 = 67.36$ km/s/Mpc, y que esa escala
—no cero (Newton) y no $\kappa_g\Omega_\Lambda = 7.1317\times10^{-11}$
m/s²— es la que aparece en galaxias dominadas por gas (SPARC) y en binarias
anchas (Gaia DR3).

## Estado honesto, sin inflar

| Afirmación | Estado | Evidencia |
|---|---|---|
| Hay exceso de velocidad a baja aceleración en binarias anchas | **Medido** | Gaia DR3, corrida 2026-12-23: +15.97% [IC95 +8.77, +22.93], N_test=651 |
| Newton (sin escala) describe la distribución completa | **Desfavorecido** | ΔlnL = −81.06 contra el mejor modelo, fracción de triples libre |
| La escala es $\kappa_g\Omega_\Lambda$ (7.13×10⁻¹¹) | **Desfavorecida** | ΔlnL = −18.06 en Gaia; excluida por el IC95 asintótico SPARC limpio |
| La escala es $\kappa_g$ (1.0416×10⁻¹⁰) y no la RAR empírica (1.20×10⁻¹⁰) | **No resuelto** | Gaia: RAR gana por ΔlnL = 4.06; la autoprueba de recuperación muestra que con esta N ambas escalas apenas se discriminan |
| $\kappa_g$ se deriva de la teoría ORIGEN (E/I) | **No** | Es la coincidencia de Milgrom (1983), $2\pi a_0 \approx cH_0$. El acoplamiento $g$ de ORIGEN sigue sin derivarse. Aquí $\kappa_g$ es hipótesis fenomenológica con ancla fija, no teorema |
| La propuesta está validada | **No todavía** | Falta: discriminar $\kappa_g$ vs RAR, definir el efecto de campo externo (EFE), y replicar en muestra no usada para formularla (Gaia DR4 con cortes congelados) |

Quien lea solo esta tabla ya sabe qué es dato, qué es álgebra, qué es
postulado y qué está descartado. El detalle está en `docs/`.

## Cómo se reproduce

1. **Notebook completo, de pe a pa** (Markdown + código, con salidas):
   `notebook/origen_kappa_gaia.ipynb`. Descarga SPARC y Gaia DR3 reales,
   selecciona pares, corre placebo, universos sintéticos, ajuste de la
   distribución completa y autoprueba de recuperación.
2. **Validación empírica aparte** (la corrida canónica de cifras):
   `python codigo/origen_pipeline.py` — Gaia DR3 real, sin modo demo.
   Salidas en `resultados/corrida-2026-12-23/` con hashes.
3. **Verificación formal**: `lean/VerificacionOrigenGaia.lean`, compilado
   con Lean 4 + Mathlib, `exit 0`, `0 sorry`. Lean prueba el álgebra
   (orden de escalas, exceso positivo de la transición, invarianza
   $v_N^2/s=g_N$); **no** prueba datos ni que la naturaleza siga la función.

## Estructura

- `docs/DEFINICIONES_Y_ESTADO.md` — constantes canónicas, origen de cada
  número (derivado / postulado / medido / literatura) y la incoherencia
  histórica de ancla H0 ya resuelta.
- `docs/TRAZABILIDAD.md` — todas las iteraciones previas con sus números,
  incluidos los descartes. Nada se borra: lo supersedido se marca.
- `docs/FALSACION_Y_CRITERIOS.md` — qué resultado mataría la propuesta,
  congelado antes de Gaia DR4.
- `codigo/origen_pipeline.py` — pipeline único: pares, placebo, sintéticos,
  ajuste, recuperación.
- `resultados/` — salidas reales con SHA-256 en `SHA256SUMS.txt`.

## Limitaciones declaradas

Triples modeladas de forma simplificada; masas estelares desde magnitud
absoluta (no `mass_flame`); sin corrección de perspectiva; efecto de campo
externo galáctico **sin definir** en la propuesta (los sintéticos lo
incluyen de forma aproximada y eso mueve el exceso predicho); la función de
transición usada en el ajuste Gaia es la RAR de McGaugh, no una forma
derivada de ORIGEN. Cada limitación y su efecto están en
`docs/DEFINICIONES_Y_ESTADO.md`.
