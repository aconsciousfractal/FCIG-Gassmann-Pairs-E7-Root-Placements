# Explicit Gassmann Pairs from E7 Root-Subsystem Placements in Sp(6,2)

Companion package for the paper

> **Explicit Gassmann Pairs from E7 Root-Subsystem Placements in Sp(6,2)**
> Oleksiy Babanskyy, 2026.

PDF: [`paper/Explicit_Gassmann_Pairs_from_E7_Root-Subsystem_Placements_in_Sp6-2.pdf`](paper/Explicit_Gassmann_Pairs_from_E7_Root-Subsystem_Placements_in_Sp6-2.pdf)

Release: [`v1.0.1`](https://github.com/aconsciousfractal/FCIG-Gassmann-Pairs-E7-Root-Placements/releases/tag/v1.0.1)

## What the paper proves

Let `G = W(E7)/{±1} ≅ Sp(6,2)`, the simple group of order `1,451,520`, acting
on the `63` antipodal root pairs of `E7` (equivalently on the nonzero vectors
of the natural symplectic `F₂`-module). Two subgroups are **Gassmann
equivalent** when every conjugacy class meets them in the same number of
elements — the same relation that produces arithmetically equivalent number
fields and isospectral manifolds.

Oshima's classification (arXiv:math/0611904) gives **46 exceptional E7
root-subsystem placement rows**. The paper proves, over that declared
universe:

- **Theorem A (census).** The 46 placements induce exactly **43** conjugacy
  classes of projective images in `G`, among which there are **exactly three**
  nonconjugate Gassmann pairs, of types `4A₁`, `A₃+2A₁`, `A₅+A₁` and orders
  `16`, `96`, `1440`. No other same-type or cross-type collision occurs.
- **Theorem B (linearization obstruction).** The three Burnside-ring
  differences span a **saturated rank-three** sublattice of the kernel of
  linearization, and all three relations are **imprimitive** (Bartel–Dokchitser).
  Every complex fixed-space dimension agrees inside each pair, so no linear
  invariant separates the members.
- **Theorem C (nonlinear separation).** On the natural 63-point action the two
  members of each pair have the same **number** of orbits but different
  **orbit-size** multisets, so the orbit profile separates all three pairs
  (though it is not a universal separator).
- **Theorem D (spectral witnesses).** Every G-equivariant operator has equal
  characteristic polynomials on the two fixed spaces; the induced pairs of
  equitable quotients of the strongly regular graph `srg(63,32,16,16)` are
  **cospectral but not permutation-similar**.

Since `Sp(6,2)` is a complete group, the members of each pair are not related
by any abstract automorphism.

Every mechanism used is **classical** (Gassmann, Perlis, Sunada,
Bartel–Dokchitser); the contribution is the explicit census, its realization
by E7 root placements, and the replayable witnesses. This is a **verified
exhibit**, not a new mechanism.

## Verify it yourself

One standalone script, standard library only, exact integer/rational
arithmetic. It runs **two independent checks**:

```bash
cd scripts
python verify.py --quick   # PART 1 census + Burnside, ~1-2 min
python verify.py           # both parts (adds the heavy classless proof), ~10 min
```

- **PART 1 — the census (Theorem A).** Rebuilds the E7 root system and the
  63-point action of `G` from scratch, reads the 46 declared Oshima placement
  rows (`scripts/e7_placement_rows_oshima.json`), rebuilds every projective
  image, and *derives* the whole collision structure: `46 → 43 → exactly 3`
  Gassmann pairs of the stated types/orders, two identical-image coincidences,
  one conjugate point-stabilizer coincidence, and nine non-Gassmann
  equal-order pairs. Non-collisions are ruled out by a conjugacy-invariant
  signature; the class-support sizes come out `5, 11, 17`.
- **PART 2 — the witnesses (Theorems B, C, D).** Reads the **de-labelled**
  explicit certificate (`certificates/DELABELLED_EXPLICIT_CERTIFICATE.json`),
  re-derives the ambient order `1451520`, the six subgroups, the orbital graph,
  and — with no class name or character value anywhere — proves the three
  pairs' Gassmann equivalence by direct ambient conjugation closure
  (`5/11/17` classes met), plus the quotient spectra, their failure of
  permutation similarity, and the saturated rank-3 imprimitive Burnside
  lattice.

Every number the verifier is responsible for (the Theorem A counts and orders,
the Section 3.3 class supports, the Theorem C orbit profiles, the Corollary 6.1
spectra, and the Theorem B lattice invariants) is recomputed and checked
against its pinned value. A mismatch anywhere returns a nonzero exit code. The
full run writes `results/verification.json`. Section 7 identifies only the
three distributed inputs that make the two replay paths independently
checkable.

Verify the complete source manifest and the compiled-paper release pins from
the repository root:

```bash
python scripts/check_manifest.py
python scripts/check_release.py
```

## Repository layout

| Path | Content |
|---|---|
| `paper/` | LaTeX source and the compiled title-named PDF |
| `scripts/verify.py` | the standalone two-part verifier |
| `scripts/e7_placement_rows_oshima.json` | the 46 declared placement rows (source: Oshima) |
| `certificates/DELABELLED_EXPLICIT_CERTIFICATE.json` | the de-labelled explicit witness object |
| `results/` | regenerated on replay (gitignored) |
| `docs/` | public claim boundary, source lock, claim ledger, and package validation |
| `MANIFEST_SHA256.txt` | SHA-256 of every tracked source file (PDF excluded) |
| `RELEASE_SHA256.txt` | SHA-256 pins for the source manifest and compiled paper |
| `REPRODUCE.md` | replay and build instructions |

## Citation

```bibtex
@misc{BabanskyyGassmannE7Sp62_2026,
  author = {Babanskyy, Oleksiy},
  title  = {Explicit {G}assmann Pairs from {$E_7$} Root-Subsystem Placements in {$\mathrm{Sp}(6,2)$}},
  year   = {2026},
  note   = {Version 1.0.1},
  url    = {https://github.com/aconsciousfractal/FCIG-Gassmann-Pairs-E7-Root-Placements}
}
```

License: MIT (see `LICENSE`). Source classification data: T. Oshima,
*A classification of subsystems of a root system*, arXiv:math/0611904 (2006).
