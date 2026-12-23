# Reproducir

Autor: Arturo Salvador Balderas Hernández · ORCID 0009-0002-9090-8778

## Notebook completo (SPARC + Gaia, con Markdown y salidas)

Abrir `notebook/origen_kappa_gaia.ipynb` y ejecutar de arriba abajo.
Requiere internet (SPARC y TAP de Gaia DR3) y los paquetes de
`requirements.txt`. Usa 1,500,000 de sistemas sintéticos por modelo.

## Validación empírica aparte (cifras canónicas)

```bash
pip install -r requirements.txt
python codigo/origen_pipeline.py
```

Gaia DR3 real, sin modo demo. Usa 3,000,000 de sistemas sintéticos por
modelo. Escribe `pares.csv`, `resultados.json` y `vtilde.png` en el
directorio actual. Cada franja de RA se acepta solo si las filas
descargadas coinciden exactas con su `COUNT(*)` previo: el TAP síncrono
truncó franjas una vez (32,769 filas contra 36,157 reales) y esa
verificación es obligatoria, no opcional.

Cifras esperadas de la corrida canónica 2026-12-23: 388,224 estrellas,
7,920 pares, exceso +15.97% [IC95 +8.77, +22.93], ajuste RAR ΔlnL=0,
κg −4.06, Ω −18.06, Newton −81.06, recuperación 4/4. El orden de filas
que devuelve el TAP varía entre descargas, así que el hash de `pares.csv`
puede cambiar aunque el conjunto de pares y las cifras sean los mismos;
lo que debe reproducirse son las cifras, no el orden.

## Verificación formal Lean 4

```bash
lake env lean lean/VerificacionOrigenGaia.lean
```

En un proyecto Lean 4 con Mathlib. Salida esperada en
`lean/salida_lean.txt`: 12 teoremas, axiomas solo
`propext, Classical.choice, Quot.sound`, `exit:0`, sin `sorryAx`.

## Hashes

`SHA256SUMS.txt` trae el SHA-256 de cada archivo del paquete.
Verificar con `sha256sum -c SHA256SUMS.txt`.
