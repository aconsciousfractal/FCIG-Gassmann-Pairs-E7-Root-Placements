# Gate History

This note is the public tail of a gate-disciplined internal development trail.
The full private trail is not shipped; the summary below records how the result
reached publication.

## Origin

The three Gassmann pairs were discovered as a by-product of a (closed) study of
whether Oshima placement data could predict exceptional root-shadow
fingerprints. That transfer/compression route was closed as a standard
reformulation with no predictive or compression value; it makes no claim here.
The separate observation — that three of the duplicated placement types are
nonconjugate Gassmann pairs in `Sp(6,2)` — was then developed on its own.

## Standalone route

- **Scope lock.** The classification universe was frozen *before* the census
  computation as the 46 Oshima E7 placement rows, with cross-type equal-order
  comparisons admitted.
- **Prior-art audit.** All mechanisms were classified as imported
  (Gassmann/Perlis, Sunada, Bartel–Dokchitser); a bounded targeted search found
  no source stating the census or the pairs. See `docs/SOURCE_LOCK.md`.
- **Classification.** The complete 46-row census was computed: 43 induced
  classes, exactly three nonconjugate Gassmann pairs; two identical-image
  coincidences and one conjugate point-stabilizer coincidence account for the
  three collapses.
- **Relation structure.** The three Burnside differences were shown to span a
  saturated rank-three sublattice with zero primitive coordinate (imprimitive).
- **De-labelled certificate.** An explicit witness object was produced
  (seven ambient generators, the orbital graph, six subgroup generator sets)
  and verified by two engines, one of which re-derives Gassmann equivalence
  classlessly.
- **Refreshed prior-art red team.** A second targeted search added the general
  problem line (Feit; Guralnick; Guralnick–Wales; de Smit–Lenstra; Klingen;
  Webster; Sutherland) and the LMFDB labeling paper as cite-always imports,
  verified non-subsuming, and named the carrier graph `srg(63,32,16,16)`. The
  shape decision was a short note.
- **External manuscript red team.** An independent reviewer re-verified all four
  theorems and every printed table with three from-scratch engines in new
  coordinatizations (matrix world rebuilt from the Appendix A generators;
  official ATLAS name layer; census replay in the E7 root-pair world) and found
  no soundness error. Four textual findings (a minor count, a page number, one
  proof-invariant wording, and one citation-scope wording) were applied.

## This package

The public verifier `scripts/verify.py` reproduces the census from scratch and
re-derives the three pairs' structure from the de-labelled certificate. See
`docs/PUBLIC_CLAIM_BOUNDARY.md` for the exact claim boundary and
`docs/RED_TEAM_REPORT.md` for the red-team summary.
