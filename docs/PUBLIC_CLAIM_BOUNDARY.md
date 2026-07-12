# Public Claim Boundary

This package claims exactly the following, and no more.

## Claimed

Let `G = W(E7)/{±1} ≅ Sp(6,2)` act on the 63 antipodal root pairs of `E7`.
Over the declared universe of the 46 exceptional E7 root-subsystem placement
rows of Oshima's classification:

1. **Census (Theorem A).** The 46 placements induce exactly 43 conjugacy
   classes of projective images, among which there are exactly three
   nonconjugate Gassmann pairs, of types `4A₁`, `A₃+2A₁`, `A₅+A₁` and orders
   `16`, `96`, `1440`. There are no further same-type or cross-type nonconjugate
   Gassmann pairs in this universe. Two row-pairs share the same projective
   image; the `D₆`/`D₆+A₁` rows are distinct but conjugate.
2. **Relation lattice (Theorem B).** The three Burnside-ring differences span a
   saturated rank-three sublattice of the kernel of linearization and are all
   imprimitive (by the imported Bartel–Dokchitser primitive-quotient theorem);
   every complex fixed-space dimension agrees inside each pair.
3. **Nonlinear separation (Theorem C).** The 63-point orbit-size profiles
   separate all three pairs, while the orbit counts (20, 11, 5) are equal and
   forced by Gassmann equivalence.
4. **Spectral witnesses (Theorem D).** Every G-equivariant operator has equal
   restricted characteristic polynomials; the three induced equitable-quotient
   pairs of `srg(63,32,16,16)` are cospectral but not permutation-similar.
5. Because `Sp(6,2)` is complete, the members of each pair are not related by
   any abstract automorphism.

All of 1–5 are recomputed and checked by `scripts/verify.py` against the
values pinned in the paper.

## Not claimed

- **No new mechanism.** Gassmann/Perlis almost-conjugacy, Sunada
  isospectrality, and Bartel–Dokchitser Brauer-relation primitivity are
  classical and imported, not re-proved or claimed as new.
- **No classification of the subgroups of `Sp(6,2)`.** Theorem A is relative to
  the declared Oshima placement universe only.
- **No new root-subsystem or reflection-subgroup classification.** The 46-row
  universe is imported from Oshima.
- **No universal separator.** The 63-point orbit profile is not a universal
  Gassmann separator, even among subgroups of `G` of the same three abstract
  types; the paper records the exact same-profile exceptions.
- **No new strongly regular graph.** The carrier `srg(63,32,16,16)` is the
  classical complement of the symplectic collinearity graph; no contribution to
  its cospectrality theory is made.
- **No existence claim.** Nonisomorphic linearly equivalent actions exist for
  every non-cyclic group (classical); the contribution is the specific census
  and realization, never existence.
- **No arithmetic-equivalence, isospectral-manifold, or number-field claim.**
  Those are the classical motivations, not results of this note.
- **No compression, predictive-transfer, or complete-invariant claim.**

The general problem of when nonconjugate subgroups induce the same permutation
character has a substantial classical literature (Feit; Guralnick;
Guralnick–Wales; de Smit–Lenstra; Klingen; Webster; Sutherland); those results
vary the ambient group and classify degrees, and none fixes `Sp(6,2)` or
subsumes this census. See `docs/SOURCE_LOCK.md`.
