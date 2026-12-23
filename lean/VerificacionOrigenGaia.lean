import Mathlib
-- Autor: Arturo Salvador Balderas Hernández · ORCID 0009-0002-9090-8778
--
-- ALCANCE (leer antes de citar): este archivo verifica ÁLGEBRA Y ANÁLISIS
-- de las funciones usadas en el paquete ORIGEN-Gaia/κg. Lean NO prueba
-- ningún dato (Gaia DR3, SPARC), NO prueba que la naturaleza siga estas
-- funciones, y NO deriva κg de primeros principios: κg = c·H0/(2π) entra
-- como definición propuesta y aquí solo se comprueban sus propiedades
-- formales (orden, signo, límites, monotonía). La parte empírica vive en
-- el pipeline y sus resultados; la parte física es la hipótesis a falsar.
open Real Filter Topology

/-- κg = c·H0/(2π) supera a la variante con factor Ω ∈ (0,1):
    c·H0·Ω/(2π) < c·H0/(2π). Solo orden algebraico entre definiciones. -/
theorem kappa_g_vs_origen (c H0 Om : ℝ) (hc : 0 < c) (hH : 0 < H0)
    (hOm0 : 0 < Om) (hOm1 : Om < 1) :
    c * H0 * Om / (2 * π) < c * H0 / (2 * π) := by
  have hpi : (0:ℝ) < 2 * π := by positivity
  apply div_lt_div_of_pos_right _ hpi
  have : c * H0 * Om < c * H0 * 1 :=
    mul_lt_mul_of_pos_left hOm1 (mul_pos hc hH)
  simpa using this

/-- Invarianza de escala: v_N²/s = g_N con v_N = √(GM/s).
    Identidad algebraica; no afirma nada sobre velocidades observadas. -/
theorem escala_vtilde_invariante (s M G : ℝ) (hs : 0 < s) (hM : 0 < M) (hG : 0 < G) :
    (Real.sqrt (G * M / s))^2 / s = G * M / s^2 := by
  rw [Real.sq_sqrt (by positivity)]; field_simp

/-- La razón de velocidad de la transición tipo RAR,
    ṽ = √(1/(1−exp(−√(g/a)))), es > 1 para g,a > 0.
    Es una propiedad de la función, no una medición. -/
theorem transicion_exceso_positivo (g a : ℝ) (hg : 0 < g) (ha : 0 < a) :
    1 < Real.sqrt (1 / (1 - Real.exp (-Real.sqrt (g / a)))) := by
  have h1 : Real.exp (-Real.sqrt (g / a)) < 1 := by
    rw [Real.exp_lt_one_iff]; have : 0 < Real.sqrt (g/a) := Real.sqrt_pos.2 (by positivity); linarith
  have h2 : (0:ℝ) < 1 - Real.exp (-Real.sqrt (g / a)) := by linarith
  have h3 : (1:ℝ) < 1 / (1 - Real.exp (-Real.sqrt (g / a))) := by
    rw [lt_div_iff₀ h2]; have h4 : Real.exp (-Real.sqrt (g/a)) > 0 := Real.exp_pos _; linarith
  calc (1:ℝ) = Real.sqrt 1 := by simp
    _ < _ := Real.sqrt_lt_sqrt (by norm_num) h3

-- Identidad algebraica; empíricamente descartada por BTFR (no es teorema físico).
theorem reduccion_1_sobre_E (c H0 Om0 E : ℝ) (hE : E ≠ 0) :
    c * (H0 * E) * (Om0 / E^2) / (2 * π) = (c * H0 * Om0 / (2 * π)) / E := by
  field_simp

/-- Orden numérico de las tres escalas candidatas tal como entran al ajuste:
    ORIGEN-Ω (7.131694e-11) < κg (1.041579e-10) < RAR (1.2e-10), en m/s².
    Solo aritmética de los valores declarados; no dice cuál ajusta mejor. -/
theorem orden_candidatas :
    (7.131694e-11 : ℝ) < 1.041579e-10 ∧ (1.041579e-10 : ℝ) < 1.2e-10 := by
  constructor <;> norm_num

/-- κg = c·H0/(2π) es positivo si c, H0 > 0. Signo de la definición. -/
theorem kappa_g_positivo (c H0 : ℝ) (hc : 0 < c) (hH : 0 < H0) :
    0 < c * H0 / (2 * π) :=
  div_pos (mul_pos hc hH) (by positivity)

/-- g_obs de la transición RAR, g/(1−exp(−√(g/a))), supera a g (Newton)
    para g,a > 0. Propiedad de la función; el exceso observado es otra cosa. -/
theorem gobs_rar_mayor_g (g a : ℝ) (hg : 0 < g) (ha : 0 < a) :
    g < g / (1 - Real.exp (-Real.sqrt (g / a))) := by
  have hx : 0 < Real.sqrt (g / a) := Real.sqrt_pos.2 (by positivity)
  have h1 : Real.exp (-Real.sqrt (g / a)) < 1 := by
    rw [Real.exp_lt_one_iff]; linarith
  have hd : (0:ℝ) < 1 - Real.exp (-Real.sqrt (g / a)) := by linarith
  have hd1 : 1 - Real.exp (-Real.sqrt (g / a)) < 1 := by
    have := Real.exp_pos (-Real.sqrt (g / a)); linarith
  rw [lt_div_iff₀ hd]
  calc g * (1 - Real.exp (-Real.sqrt (g / a))) < g * 1 :=
        mul_lt_mul_of_pos_left hd1 hg
    _ = g := mul_one g

/-- La misma g_obs supera incluso su asíntota profunda √(g·a):
    √(g·a) < g/(1−exp(−√(g/a))) para g,a > 0.
    Clave: 1−exp(−x) < x para x > 0. Solo análisis de la función. -/
theorem gobs_rar_mayor_asintotica (g a : ℝ) (hg : 0 < g) (ha : 0 < a) :
    Real.sqrt (g * a) < g / (1 - Real.exp (-Real.sqrt (g / a))) := by
  have hx : 0 < Real.sqrt (g / a) := Real.sqrt_pos.2 (by positivity)
  have h1 : Real.exp (-Real.sqrt (g / a)) < 1 := by
    rw [Real.exp_lt_one_iff]; linarith
  have hd : (0:ℝ) < 1 - Real.exp (-Real.sqrt (g / a)) := by linarith
  -- 1 − exp(−x) < x, vía 1 + (−x) < exp(−x) para x ≠ 0
  have hdx : 1 - Real.exp (-Real.sqrt (g / a)) < Real.sqrt (g / a) := by
    have h := Real.add_one_lt_exp (x := -Real.sqrt (g / a))
      (ne_of_lt (neg_lt_zero.mpr hx))
    linarith
  -- √(g·a) · √(g/a) = g
  have hprod : Real.sqrt (g * a) * Real.sqrt (g / a) = g := by
    rw [← Real.sqrt_mul (by positivity : (0:ℝ) ≤ g * a)]
    have : g * a * (g / a) = g ^ 2 := by field_simp
    rw [this, Real.sqrt_sq hg.le]
  rw [lt_div_iff₀ hd]
  calc Real.sqrt (g * a) * (1 - Real.exp (-Real.sqrt (g / a)))
      < Real.sqrt (g * a) * Real.sqrt (g / a) :=
        mul_lt_mul_of_pos_left hdx (Real.sqrt_pos.2 (mul_pos hg ha))
    _ = g := hprod

/-- Forma aditiva tipo ORIGEN, g + √(g·a): supera a cada sumando por separado
    para g,a > 0. Comparación algebraica entre formas, no ajuste a datos. -/
theorem forma_origen_mayor (g a : ℝ) (hg : 0 < g) (ha : 0 < a) :
    Real.sqrt (g * a) < g + Real.sqrt (g * a) ∧
    g < g + Real.sqrt (g * a) := by
  have h : 0 < Real.sqrt (g * a) := Real.sqrt_pos.2 (mul_pos hg ha)
  constructor <;> linarith

/-- Monotonía en la escala: a mayor a₀, mayor razón de velocidad
    √(1/(1−exp(−√(g/a₀)))) a g fijo. Por eso RAR (a₀ mayor) predice
    más exceso que κg y κg más que ORIGEN-Ω, dentro de esta familia. -/
theorem monotonia_en_a0 (g a1 a2 : ℝ) (hg : 0 < g) (ha1 : 0 < a1)
    (h : a1 < a2) :
    Real.sqrt (1 / (1 - Real.exp (-Real.sqrt (g / a1)))) <
    Real.sqrt (1 / (1 - Real.exp (-Real.sqrt (g / a2)))) := by
  have ha2 : 0 < a2 := lt_trans ha1 h
  have hx1 : 0 < Real.sqrt (g / a1) := Real.sqrt_pos.2 (by positivity)
  have hx2 : 0 < Real.sqrt (g / a2) := Real.sqrt_pos.2 (by positivity)
  have hd1 : (0:ℝ) < 1 - Real.exp (-Real.sqrt (g / a1)) := by
    have : Real.exp (-Real.sqrt (g / a1)) < 1 := by
      rw [Real.exp_lt_one_iff]; linarith
    linarith
  have hd2 : (0:ℝ) < 1 - Real.exp (-Real.sqrt (g / a2)) := by
    have : Real.exp (-Real.sqrt (g / a2)) < 1 := by
      rw [Real.exp_lt_one_iff]; linarith
    linarith
  -- √(g/a2) < √(g/a1)
  have hdiv : g / a2 < g / a1 := by
    rw [div_lt_div_iff₀ ha2 ha1]
    exact mul_lt_mul_of_pos_left h hg
  have hsqrt : Real.sqrt (g / a2) < Real.sqrt (g / a1) :=
    Real.sqrt_lt_sqrt (by positivity) hdiv
  -- exp(−√(g/a1)) < exp(−√(g/a2)), luego el denominador de a2 es menor
  have hexp : Real.exp (-Real.sqrt (g / a1)) < Real.exp (-Real.sqrt (g / a2)) :=
    Real.exp_lt_exp.2 (by linarith)
  have hden : 1 - Real.exp (-Real.sqrt (g / a2)) <
      1 - Real.exp (-Real.sqrt (g / a1)) := by linarith
  exact Real.sqrt_lt_sqrt (by positivity)
    (one_div_lt_one_div_of_lt hd2 hden)

/-- Límite newtoniano de la transición: cuando g → ∞ (régimen de alta
    aceleración), la razón de velocidad tiende a 1, es decir, la función
    recupera Newton. Propiedad analítica de la función propuesta. -/
theorem limite_newtoniano (a : ℝ) (ha : 0 < a) :
    Tendsto (fun g => Real.sqrt (1 / (1 - Real.exp (-Real.sqrt (g / a)))))
      atTop (nhds 1) := by
  have h1 : Tendsto (fun g : ℝ => Real.sqrt (g / a)) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp (tendsto_id.atTop_div_const ha)
  have h2 : Tendsto (fun g : ℝ => Real.exp (-Real.sqrt (g / a)))
      atTop (nhds 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp h1
  have h3 : Tendsto (fun g : ℝ => 1 - Real.exp (-Real.sqrt (g / a)))
      atTop (nhds 1) := by
    simpa using tendsto_const_nhds.sub h2
  have h4 : Tendsto (fun g : ℝ => (1 - Real.exp (-Real.sqrt (g / a)))⁻¹)
      atTop (nhds 1) := by
    simpa only [Pi.inv_apply, inv_one] using h3.inv₀ one_ne_zero
  simpa only [Function.comp_def, Real.sqrt_one, one_div] using
    (Real.continuous_sqrt.tendsto 1).comp h4

/-- Definición de exceso: (test/base − 1) > 0 ↔ base < test, para base > 0.
    Fija el signo de la cantidad reportada; no valida su valor medido. -/
theorem exceso_definicion (base test : ℝ) (hb : 0 < base) :
    (test / base - 1) > 0 ↔ base < test := by
  constructor
  · intro h
    have : (1:ℝ) < test / base := by linarith
    rwa [lt_div_iff₀ hb, one_mul] at this
  · intro h
    have : (1:ℝ) < test / base := by
      rw [lt_div_iff₀ hb, one_mul]; exact h
    linarith

#print axioms kappa_g_vs_origen
#print axioms escala_vtilde_invariante
#print axioms transicion_exceso_positivo
#print axioms reduccion_1_sobre_E
#print axioms orden_candidatas
#print axioms kappa_g_positivo
#print axioms gobs_rar_mayor_g
#print axioms gobs_rar_mayor_asintotica
#print axioms forma_origen_mayor
#print axioms monotonia_en_a0
#print axioms limite_newtoniano
#print axioms exceso_definicion
