# Red-Team Report

The result was red-teamed in three independent mathematical passes, and the
assembled package was reviewed once more before publication.

## 1. Internal prior-art and shape red team

A refreshed targeted prior-art search on (a) the three explicit `Sp(6,2)`
pairs and (b) the complete E7 46-placement classification returned negative on
the census and the pairs. It also surfaced the classical general problem line
(Feit; Guralnick; Guralnick–Wales; de Smit–Lenstra; Klingen; Webster;
Sutherland), which was verified **non-subsuming**: those results vary the
ambient group and classify the degrees at which nonconjugate subgroups can
induce the same permutation character (at most products of two primes), whereas
the coset degrees here are `90720 = 2⁵·3⁴·5·7`, `15120 = 2⁴·3³·5·7`, and
`1008 = 2⁴·3²·7`, all outside that range. The carrier graph was identified as
the classical `srg(63,32,16,16)`, and it was noted that `Sp(6,2)` is complete
(so the pairs are automorphism-inequivalent). The shape decision was a short
note; all mechanisms are imported.

## 2. External manuscript red team (independent reviewer)

An independent reviewer re-verified all four theorems and every printed table
with **three from-scratch engines** in coordinatizations disjoint from the
production pipeline:

- **Matrix world** rebuilt from *only* the 26 generators printed in Appendix A:
  the unique invariant symplectic form was recovered, the 26 generators alone
  were shown to generate all `1,451,520` elements, Gassmann equivalence was
  proved by true ambient conjugation closure (`5/11/17` classes with equal
  counts), and the orbit profiles, quotient spectra, non-permutation-similarity,
  and the `3×7` Burnside matrix (35 minors, gcd 1) were reproduced.
- **Official ATLAS name layer** via an independent interpreter of the standard
  word program: all 30 class sizes were computed independently and sum to `|G|`;
  the Section 3.3 named class supports matched exactly.
- **Census replay** in a third (E7 root-pair) coordinatization: `46 → 43 →
  exactly three`, with the `D₆`/`D₆+A₁` conjugacy proved constructively.

**Verdict: the draft holds; no soundness finding.** Four textual findings were
returned and applied: a minor count (`twenty → thirty-five` `3×3` minors of the
`3×7` matrix; the gcd-1 claim is unaffected), a page number (Gassmann 1926 is
pp. 665–675), one proof-invariant wording (Corollary 6.1 uses the matrix-only
row invariant), and one citation-scope wording (the Webster citation supports
the weaker linear-equivalence phenomenon). A coordinatization trap was recorded:
the Appendix A matrices and the de-labelled permutation certificate live in
different coordinatizations, and only intrinsic invariants bridge them.

## 3. Documentary red team of the assembled package

A final independent review audited the assembled public package itself and
returned **zero mathematical findings**: the verifier reruns byte-identically
across runs, the manifest self-checks, the shipped certificate is byte-identical
to the internal witness object, and the shipped placement rows equal the
internal rows as a multiset. Six textual and packaging items were returned and
applied: the paper now names this companion repository and its verifier in a
`Data and Code Availability` section and frames the internal-provenance hashes
of Section 7 as a development chain; the README verification scope and the
`REPRODUCE.md` engine-independence wording were tightened; the verifier's
transitivity comment was corrected; and the governance record was completed. No
claim, theorem, certificate, or displayed number changed.

## 4. Reproducibility

The shipped verifier `scripts/verify.py` re-establishes both halves
independently: the census from a from-scratch E7 rebuild, and the three pairs'
structure from the de-labelled certificate with no class data. Both must pass.

## Standing boundary

No soundness issue survived any pass. The claim boundary
(`docs/PUBLIC_CLAIM_BOUNDARY.md`) restricts the result to a census over the
declared Oshima universe with imported mechanisms; there is no new-mechanism,
all-subgroup-classification, universal-separator, or existence claim.
