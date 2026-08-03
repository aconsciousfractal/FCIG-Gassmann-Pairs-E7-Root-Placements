# Claim Ledger (public package)

One row per claim shipped with this package, with its verification pointer and
scope caveat. The authoritative scope statement remains
`docs/PUBLIC_CLAIM_BOUNDARY.md`. Universe:
`G = W(E7)/{±1} ≅ Sp(6,2)` on the 63 antipodal `E7` root pairs, over the declared
46 exceptional `E7` root-subsystem placement rows of Oshima's classification.

The level column uses the public taxonomy in
[`Gate-Disciplined-Computational-Mathematics/docs/CLAIM_LEVELS.md`](https://github.com/aconsciousfractal/Gate-Disciplined-Computational-Mathematics/blob/main/docs/CLAIM_LEVELS.md).

| ID | Level | Claim | Verified by | Scope caveat |
|---|---|---|---|---|
| C1 (Thm A) | CL3 | The 46 placements induce exactly `43` conjugacy classes of projective images, among which there are exactly **three** nonconjugate Gassmann pairs, of types `4A₁`, `A₃+2A₁`, `A₅+A₁` and orders `16`, `96`, `1440`; no further nonconjugate Gassmann pairs in this universe. Two row-pairs share a projective image; the `D₆`/`D₆+A₁` rows are distinct but conjugate. | `scripts/verify.py` (recomputes and checks against the paper-pinned values; standalone verifier 19/19). | Relative to the declared Oshima 46-placement universe only; not a classification of subgroups of `Sp(6,2)`. |
| C2 (Thm B) | CL4 | The three Burnside-ring differences span a saturated rank-three sublattice of the kernel of linearization and are all imprimitive; every complex fixed-space dimension agrees inside each pair. | `scripts/verify.py`; imprimitivity via the imported Bartel–Dokchitser primitive-quotient theorem. | Bartel–Dokchitser primitivity is classical and imported, not re-proved. |
| C3 (Thm C) | CL3 | The 63-point orbit-size profiles separate all three pairs, while the orbit counts `(20, 11, 5)` are equal and forced by Gassmann equivalence. | `scripts/verify.py` (from-scratch recomputation of the profiles). | Separation is by the bounded profile only; no complete-invariant claim. |
| C4 (Thm D) | CL5 | Every `G`-equivariant operator has equal restricted characteristic polynomials; the three induced equitable-quotient pairs of `srg(63,32,16,16)` are cospectral but not permutation-similar. | **Paper proof** for the universal "every `G`-equivariant operator" statement; `scripts/verify.py` checks the **three concrete quotient pairs** (it does not, and cannot, replay the universal claim). | Gassmann/Perlis almost-conjugacy and Sunada isospectrality are classical, imported. |
| C5 | CL4 | Because `Sp(6,2)` is complete, the members of each pair are not related by any abstract automorphism. | Paper argument (completeness of `Sp(6,2)`), consistent with the verifier's group data. | Bounded finite statement; no new group-theoretic result claimed. |
