# Source Lock

Everything in this package is either (a) imported classical prior art, cited
here, or (b) derived by the standalone verifier. This file lists (a).

## Classification universe (imported)

- **T. Oshima**, *A classification of subsystems of a root system*,
  arXiv:math/0611904 (2006). Supplies the 46 exceptional E7 root-subsystem
  placement rows (the declared classification universe), realized in the FCIG
  exceptional-shadow census package. The rows and their explicit generator
  roots are in `scripts/e7_placement_rows_oshima.json`.
- **E. B. Dynkin and A. N. Minchenko**, *Enhanced Dynkin diagrams and Weyl
  orbits*, arXiv:0909.2289 (2009). Background: in E7 each of the six types
  `A₅, A₃+A₁, 3A₁` (charge 3) and `A₅+A₁, A₃+2A₁, 4A₁` (charge 4) splits into
  two Weyl orbits.

## Mechanism (imported, classical)

- **F. Gassmann**, Math. Z. 25 (1926), 665–675. Almost-conjugate subgroups and
  equal induced characters.
- **R. Perlis**, J. Number Theory 9 (1977), 342–360. Arithmetic equivalence.
- **T. Sunada**, Ann. of Math. 121 (1985), 169–186. Isospectral quotients from
  almost-conjugate subgroups.
- **A. Bartel and T. Dokchitser**, *Brauer relations in finite groups*, J. Eur.
  Math. Soc. 17 (2015), 2473–2512. Theorem 4.3: for a nonabelian simple group
  the primitive Brauer-relation quotient is infinite cyclic, with coordinate the
  `[G/G]`-coefficient (used as a black box for imprimitivity).
- **H. Kammeyer and S. Kionke**, *Gassmann triples with special cycle types and
  applications*, Proc. Edinb. Math. Soc. 67 (2024), 1115–1124. Cycle-type
  rigidity (the pairs here necessarily avoid its hypotheses).

## The general problem line (imported; verified non-subsuming)

The following classify or bound the degrees at which nonconjugate subgroups
induce the same permutation character, varying the ambient group. None fixes
`Sp(6,2)`; the coset degrees here (`90720`, `15120`, `1008`) lie outside the
classified two-prime range.

- **W. Feit**, Proc. Sympos. Pure Math. 37 (1980), 175–181.
- **R. M. Guralnick**, J. Algebra 81 (1983), 312–319.
- **R. M. Guralnick and D. B. Wales**, J. Algebra 96 (1985), 94–113.
- **B. de Smit and H. W. Lenstra, Jr.**, J. Algebra 228 (2000), 270–285.
- **N. Klingen**, *Arithmetical Similarities*, Oxford Univ. Press, 1998.
- **B. Webster**, J. Algebra 317 (2007), 306–323. Nonisomorphic linearly
  equivalent `G`-sets exist for every non-cyclic group (existence is cheap).
- **A. V. Sutherland**, *Stronger arithmetic equivalence*, Discrete Analysis
  2021:23 (arXiv:2104.01956).

## Ambient-group and database infrastructure (imported)

- **ATLAS of Finite Groups** (Conway–Curtis–Norton–Parker–Wilson, 1985):
  `S6(2) = Sp(6,2)` has order `1,451,520`, 30 conjugacy classes, trivial center
  and outer automorphism group (completeness).
- **A. E. Brouwer and H. Van Maldeghem**, *Strongly Regular Graphs*, Cambridge
  Univ. Press, 2022: the carrier graph is the complement of the symplectic
  collinearity graph, `srg(63,32,16,16)`, spectrum `32¹ 4²⁷ (−4)³⁵`.
- **LMFDB** abstract-groups database (Combes–Jones–Paulhus–Roe–Roy–Schiavone,
  arXiv:2409.09189): its deterministic subgroup labels are built on Gassmann
  classes; the six subgroup records for `1451520.a` carry the fallback label
  format, so no Gassmann classes are published there for this group. The
  explicit `6×6` `F₂` generators shipped in Appendix A of the paper are those
  LMFDB records.

## Derived, not imported

The statement that the 46 placements induce exactly 43 classes with exactly
three Gassmann pairs, the pairs' orders and class supports, their orbit
profiles, quotient spectra, non-permutation-similarity, and the saturated
rank-3 imprimitive relation lattice are all recomputed by `scripts/verify.py`
from the E7 root arithmetic and the de-labelled certificate.
