# Reproduce

Everything below needs only Python 3.9+ (standard library, exact integer and
rational arithmetic — no numpy, no external packages) and, for the paper, a
TeX distribution.

## Replay the verifier

```bash
cd scripts
python verify.py --quick   # PART 1 census + Burnside, ~1-2 min
python verify.py           # both parts, ~10 min
```

### PART 1 — the census (Theorem A), from scratch

The verifier:

1. rebuilds the `E7` root system (126 roots, 63 antipodal pairs) and the
   32-valent non-orthogonality graph directly from integer root arithmetic —
   no data file is read for the group;
2. reads the 46 declared placement rows from
   `scripts/e7_placement_rows_oshima.json` (each row is a subsystem type with
   explicit generator roots, imported from Oshima; see "What is imported"
   below) and rebuilds every projective placement image in `G`;
3. recomputes each image's order and 63-point orbit profile and checks them;
4. groups the images by order (only equal-order rows can collide) and, using a
   conjugacy-invariant signature (cycle type plus graph power-traces),
   classifies every equal-order pair as identical-image, conjugate, a
   nonconjugate Gassmann pair, or nonconjugate non-Gassmann;
5. checks `46 → 43` induced classes, **exactly three** nonconjugate Gassmann
   pairs of types/orders `4A₁`/16, `A₃+2A₁`/96, `A₅+A₁`/1440 with class
   supports `5/11/17`, two identical-image coincidences, and one conjugate
   point-stabilizer coincidence — all against the paper's pinned values.

Because the signature is a genuine conjugacy invariant, subgroups with
different signature-histograms are certainly non-Gassmann, so PART 1 rigorously
rules out non-collisions. The three identified pairs are then re-proved
genuinely Gassmann in PART 2 with no signature assumption.

The three pairs PART 1 flags (by type, order, class support, and orbit profile)
are exactly the three pairs recorded in the de-labelled certificate that PART 2
proves Gassmann classlessly. The two engines therefore corroborate one another:
PART 1 derives the collision structure from the placement rows without reading
the certificate, and PART 2 proves the equivalence from the certificate without
reading the placement rows. Neither depends on the other's output.

### PART 2 — the witnesses (Theorems B, C, D), certificate-only

The verifier reads exactly one file, the de-labelled certificate, imports only
the standard library, and re-derives:

1. the ambient order `1451520` and transitivity on the 63 points (full
   closure of the seven ambient involution generators);
2. the six subgroup orders `16/16/96/96/1440/1440` and their orbit profiles;
3. the orbital graph: symmetric, 32-valent;
4. **Gassmann equivalence without class names** — each pair's elements are
   partitioned into ambient conjugacy classes by direct conjugation closure,
   meeting `5`, `11`, `17` classes with equal member counts;
5. the equitable quotient spectra from the annihilating polynomial
   `(Q−32)(Q−4)(Q+4)=0` and the trace, their agreement with the certificate,
   and their failure of permutation similarity;
6. the Burnside coefficient matrix: rank 3, maximal-minor gcd 1 (saturated),
   trivial coordinate zero (imprimitive).

Exit code 0 and `"pass": true` mean every check succeeded. The full run writes
`results/verification.json`.

## Check the package integrity

```bash
python scripts/check_manifest.py
python scripts/check_release.py
```

The first command verifies every distributed source and certificate listed in
`MANIFEST_SHA256.txt`. The second verifies that manifest and the compiled paper
against `RELEASE_SHA256.txt`. Both checks reject malformed, duplicate, absolute,
or parent-traversing paths and return a nonzero exit code on any mismatch.

## Build the paper

The manuscript is a multi-file LaTeX document: `paper/main.tex` inputs
`paper/macros.tex` and `paper/sections/01..08`, with bibliography
`paper/refs.bib`. It sets `\pdfinfoomitdate=1`, `\pdfsuppressptexinfo=-1`, and
`\pdftrailerid{}`, so the build is timestamp-free. The PDF is **not** hash-pinned
in `MANIFEST_SHA256.txt`, because PDF bytes still depend on the TeX
distribution; the pinned, environment-independent object is the LaTeX source.
The distributed PDF is separately pinned by `RELEASE_SHA256.txt`.
Rebuild from `paper/` with the title-named job target:

```bash
job=Explicit_Gassmann_Pairs_from_E7_Root-Subsystem_Placements_in_Sp6-2
pdflatex -interaction=nonstopmode -halt-on-error -jobname="$job" main.tex
bibtex "$job"
pdflatex -interaction=nonstopmode -halt-on-error -jobname="$job" main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname="$job" main.tex
```

## What is imported rather than replayed

The **classification universe** — which E7 root-subsystem types occur and the
46 placement rows with their generator roots — is imported from the public
source [arXiv:math/0611904](https://arxiv.org/abs/math/0611904) (T. Oshima,
*A classification of subsystems of a root system*), as realized in the FCIG
exceptional-shadow census package. Everything else — that these placements
induce exactly 43 classes with exactly three Gassmann pairs, and every
structural fact about those pairs — is derived by the verifier. The
representation-theoretic mechanisms (Gassmann/Perlis almost-conjugacy,
Sunada isospectrality, Bartel–Dokchitser primitive Brauer relations) are
classical and cited, never re-proved or claimed.
