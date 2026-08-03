# Reviewer Quickstart

Fifteen minutes to check everything that matters.

1. **Read the paper** (10 pages):
   `paper/Explicit_Gassmann_Pairs_from_E7_Root-Subsystem_Placements_in_Sp6-2.pdf`.
   Theorem A (census) is in Sections 1 and 3; Theorem B (relation lattice) in
   Section 4; Theorem C (63-point separation) in Section 5; Theorem D (spectral
   witnesses) in Section 6; the boundary and two-engine reproducibility in
   Section 7; explicit matrix generators in Appendix A.

2. **Smoke-replay the census** (~1–2 min, Python 3.9+, no dependencies):

   ```bash
   cd scripts
   python verify.py --quick
   ```

   This rebuilds the E7 root system and the 63-point action of `Sp(6,2)` from
   scratch, rebuilds all 46 projective placement images, and verifies
   `46 → 43 → exactly three` Gassmann pairs (types `4A₁`/16, `A₃+2A₁`/96,
   `A₅+A₁`/1440; class supports `5/11/17`), the two identical-image
   coincidences, and the one conjugate point-stabilizer coincidence.

3. **Full replay** (~10 min): the same script without `--quick`. It adds the
   certificate-only witness engine, which re-derives the ambient order
   `1451520` and — with no class name or character value anywhere — proves the
   three pairs' Gassmann equivalence by direct ambient conjugation closure, and
   recomputes the quotient spectra, non-permutation-similarity, and the
   saturated rank-3 imprimitive Burnside lattice. It writes
   `results/verification.json`.

4. **Boundary and integrity check**: `docs/PUBLIC_CLAIM_BOUNDARY.md` states exactly what is
   and is not claimed (in particular: a census relative to the declared Oshima
   universe, not a classification of all subgroups of `Sp(6,2)`, and no new
   mechanism); `docs/SOURCE_LOCK.md` lists the imported prior art; and
   `docs/RED_TEAM_REPORT.md` records the public package-validation surface.
   From the repository root, run `python scripts/check_manifest.py` and
   `python scripts/check_release.py` to verify every source pin and the
   compiled paper.

The two engines are independent: the census reads only the placement rows and
rebuilds `E7`; the witness engine reads only the de-labelled certificate and
uses no class data. Both must pass. A mismatch anywhere returns a nonzero exit
code.
