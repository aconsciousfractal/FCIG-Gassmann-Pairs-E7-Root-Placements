# Public Package Validation

This report records the checks applied to the reader-facing release package.
It is not additional evidence for the mathematical claims: those claims and
their exact limits are stated in `docs/PUBLIC_CLAIM_BOUNDARY.md`.

## Mathematical replay

The standard-library verifier supplies two independent public replay paths:

- `python scripts/verify.py --quick` rebuilds the `E7` root-pair action and the
  complete 46-row census;
- `python scripts/verify.py` additionally verifies the de-labelled certificate,
  Gassmann equivalence, quotient spectra, orbit profiles, and Burnside lattice.

Both commands fail with a nonzero exit code if a pinned value changes.

## Package integrity

- `python scripts/check_manifest.py` verifies every distributed source and
  certificate listed in `MANIFEST_SHA256.txt`.
- `python scripts/check_release.py` verifies both the source manifest and the
  compiled paper against `RELEASE_SHA256.txt`.
- The checks reject malformed, duplicate, absolute, or parent-traversing paths.

## Reader-surface review

The release was scanned for machine-local paths, credentials, absent required
files, duplicate canonical papers, and development-only status language. The
README, reviewer quickstart, reproduction guide, paper, claim boundary, source
lock, certificate, manifest, and release checksum form one self-contained
public surface.

## Claim boundary

The package is a census over the declared 46-row Oshima placement universe. It
does not claim a classification of all subgroups of `Sp(6,2)`, a new Gassmann or
Sunada mechanism, a universal separator, a new strongly regular graph, or a
new existence theorem. The imported results and data sources are listed in
`docs/SOURCE_LOCK.md`.
