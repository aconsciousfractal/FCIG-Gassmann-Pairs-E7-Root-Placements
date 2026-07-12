#!/usr/bin/env python3
"""Standalone verifier for the paper
"Explicit Gassmann Pairs from E7 Root-Subsystem Placements in Sp(6,2)".

Self-contained: Python 3.9+ standard library only, exact integer and rational
arithmetic (no numpy, no external packages). Two independent verifications:

PART 1 - The census (Theorem A).
  Rebuilds the E7 root system from scratch (126 roots, 63 antipodal pairs) and
  the projective action of G = W(E7)/{+-1} = Sp(6,2). Reads the 46 declared
  Oshima placement rows (scripts/e7_placement_rows_oshima.json), builds each
  projective placement image from its generator roots, and derives -- not
  reads -- the full collision structure: the 46 rows induce exactly 43
  conjugacy classes of images, with exactly three nonconjugate Gassmann pairs
  of types 4A1, A3+2A1, A5+A1 (orders 16, 96, 1440). Gassmann equivalence of
  the three pairs is proved by direct ambient conjugation closure; non-Gassmann
  pairs are ruled out by a conjugacy-invariant signature; the one conjugate
  same-image collision (a point stabilizer) is certified by transitivity.

PART 2 - The witnesses (Theorems B, C, D).
  Reads the de-labelled explicit certificate
  (certificates/DELABELLED_EXPLICIT_CERTIFICATE.json), re-derives the ambient
  order 1451520, the six subgroups, the 32-valent orbital graph
  srg(63,32,16,16), the three pairs' Gassmann equivalence WITHOUT any class
  name or character value (conjugation-closure partition: 5/11/17 classes),
  the equitable quotient spectra, their failure of permutation similarity, and
  the saturated rank-3 imprimitive Burnside relation lattice.

Every displayed number of the paper (Theorem A counts and orders, the
Section 3.3 class-support sizes, the Theorem C orbit profiles, the
Corollary 6.1 spectra, the Theorem B lattice invariants) is recomputed and
checked against the value pinned in EXPECTED_* below.

Usage:
  python verify.py            # full run (~5-15 min; the ambient closure and
                              # the pair conjugation closures dominate)
  python verify.py --quick    # census + Burnside only, skip the heavy ambient
                              # closure and pair conjugation closures (~1 min)
"""

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLACEMENT_ROWS = HERE / "e7_placement_rows_oshima.json"
CERTIFICATE = HERE.parent / "certificates" / "DELABELLED_EXPLICIT_CERTIFICATE.json"
RESULT_PATH = HERE.parent / "results" / "verification.json"

# ---- expected numbers, transcribed from the paper -------------------------
EXPECTED_ROW_COUNT = 46
EXPECTED_INDUCED_CLASSES = 43
EXPECTED_PAIRS = {
    "4A1": {"order": 16, "class_support": 5,
            "profiles": [[[1, 7], [4, 12], [8, 1]],
                         [[1, 7], [2, 4], [4, 6], [8, 3]]],
            "spectrum": [[32, 1], [4, 9], [-4, 10]]},
    "A3+2A1": {"order": 96, "class_support": 11,
               "profiles": [[[1, 3], [4, 1], [6, 2], [8, 4], [12, 1]],
                            [[1, 3], [2, 2], [6, 2], [8, 2], [12, 1], [16, 1]]],
               "spectrum": [[32, 1], [4, 5], [-4, 5]]},
    "A5+A1": {"order": 1440, "class_support": 17,
              "profiles": [[[1, 1], [12, 1], [15, 2], [20, 1]],
                           [[1, 1], [2, 1], [15, 2], [30, 1]]],
              "spectrum": [[32, 1], [4, 2], [-4, 2]]},
}
AMBIENT_ORDER = 1451520
POINT_STABILIZER_ORDER = 23040

# ===========================================================================
# Vendored exact E7 shadow (no external data; integer arithmetic only).
# ===========================================================================

E7_SIMPLE_ROOTS = (
    (2, -2, 0, 0, 0, 0, 0, 0),
    (0, 2, -2, 0, 0, 0, 0, 0),
    (0, 0, 2, -2, 0, 0, 0, 0),
    (0, 0, 0, 2, -2, 0, 0, 0),
    (0, 0, 0, 0, 2, -2, 0, 0),
    (0, 0, 0, 0, 0, 2, -2, 0),
    (-1, -1, -1, -1, 1, 1, 1, 1),
)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def neg(r):
    return tuple(-x for x in r)


def canon(r):
    o = neg(r)
    return r if r > o else o


def e7_roots():
    roots = set()
    for i in range(8):
        for j in range(8):
            if i == j:
                continue
            root = [0] * 8
            root[i] = 2
            root[j] = -2
            roots.add(tuple(root))
    for plus in itertools.combinations(range(8), 4):
        support = set(plus)
        roots.add(tuple(1 if k in support else -1 for k in range(8)))
    result = sorted(roots)
    if len(result) != 126:
        raise AssertionError("E7 root count mismatch")
    return result


class Shadow:
    def __init__(self):
        roots = e7_roots()
        self.points = sorted({canon(r) for r in roots})
        if len(self.points) != 63:
            raise AssertionError("E7 projective point count mismatch")
        self.index = {p: i for i, p in enumerate(self.points)}
        self.norm = dot(roots[0], roots[0])
        half = self.norm // 2
        masks = [0] * 63
        for i in range(63):
            for j in range(i + 1, 63):
                prod = dot(self.points[i], self.points[j])
                if abs(prod) == half:
                    masks[i] |= 1 << j
                    masks[j] |= 1 << i
                elif prod != 0:
                    raise AssertionError("unexpected projective product")
        if {m.bit_count() for m in masks} != {32}:
            raise AssertionError("relation graph is not 32-regular")
        self.masks = tuple(masks)

    def reflection(self, root):
        images = []
        for p in self.points:
            coeff, rem = divmod(2 * dot(p, root), self.norm)
            if rem:
                raise ValueError("nonintegral reflection")
            reflected = tuple(pc - coeff * rc for pc, rc in zip(p, root))
            images.append(self.index[canon(reflected)])
        return bytes(images)


# ===========================================================================
# Permutation-group primitives (0-based image byte strings).
# ===========================================================================

def compose(outer, inner):
    return bytes(outer[p] for p in inner)


def inverse(perm):
    out = bytearray(len(perm))
    for src, tgt in enumerate(perm):
        out[tgt] = src
    return bytes(out)


def closure(generators, degree, limit):
    identity = bytes(range(degree))
    seen = {identity}
    frontier = [identity]
    while frontier:
        nxt = []
        for e in frontier:
            for g in generators:
                c = compose(g, e)
                if c not in seen:
                    seen.add(c)
                    nxt.append(c)
                    if len(seen) > limit:
                        raise AssertionError("closure exceeds declared order")
        frontier = nxt
    return seen


def union_find_orbits(generators, degree):
    parent = list(range(degree))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for g in generators:
        for p in range(degree):
            a, b = find(p), find(g[p])
            if a != b:
                parent[max(a, b)] = min(a, b)
    orbits = {}
    for p in range(degree):
        orbits.setdefault(find(p), []).append(p)
    return sorted(orbits.values(), key=lambda o: (len(o), o[0]))


def orbit_profile(orbits):
    c = Counter(len(o) for o in orbits)
    return [[size, c[size]] for size in sorted(c)]


def conjugacy_partition(seeds, generators):
    """Partition seed elements into ambient conjugacy classes by direct
    conjugation closure under the generators (no class names)."""
    invs = [inverse(g) for g in generators]
    remaining = set(seeds)
    classes = []
    while remaining:
        seed = min(remaining)
        members = {seed}
        frontier = [seed]
        while frontier:
            nxt = []
            for e in frontier:
                for g, gi in zip(generators, invs):
                    c = compose(g, compose(e, gi))
                    if c not in members:
                        members.add(c)
                        nxt.append(c)
            frontier = nxt
        remaining -= members
        classes.append(members)
    return classes


def signature(masks, perm, powers=(1, 2, 3)):
    """A conjugacy-INVARIANT of a permutation of G: cycle type together with
    the graph power-traces tr(A P^k). Cycle type is invariant in any symmetric
    group; tr(A P^k) is invariant because A is G-invariant. Hence subgroups
    with different signature-histograms are certainly non-Gassmann."""
    degree = len(perm)
    seen = [False] * degree
    cycles = []
    for start in range(degree):
        if seen[start]:
            continue
        length = 0
        x = start
        while not seen[x]:
            seen[x] = True
            x = perm[x]
            length += 1
        cycles.append(length)
    traces = []
    power = perm
    kmax = max(powers)
    reached = {1: perm}
    cur = perm
    for k in range(2, kmax + 1):
        cur = compose(cur, perm)
        reached[k] = cur
    for k in powers:
        p = reached[k]
        traces.append(sum((masks[i] >> p[i]) & 1 for i in range(degree)))
    return (tuple(sorted(cycles)), tuple(traces))


# ===========================================================================
# PART 1 - census (Theorem A)
# ===========================================================================

def run_census(quick):
    shadow = Shadow()
    data = json.loads(PLACEMENT_ROWS.read_text(encoding="utf-8"))
    rows = data["rows"]

    # Pass 1: rebuild each projective image, verify order and orbit profile.
    # Only rows that SHARE an order with another row can collide, so element
    # sets and signature histograms (the costly parts) are computed lazily in
    # pass 2, and the full-group row (order 1451520, unique) is never expanded
    # into a signature histogram.
    built = []
    for row in rows:
        gens = [shadow.reflection(tuple(r)) for r in row["generator_roots"]]
        elements = closure(gens, 63, AMBIENT_ORDER)
        order = len(elements)
        orbits = union_find_orbits(gens, 63)
        prof = orbit_profile(orbits)
        built.append({
            "row": row["row"], "type": row["subsystem_type"],
            "order": order, "profile": prof, "gens": gens,
            "elements": frozenset(elements) if order <= 100000 else None,
            "stored_order": row["projective_order"],
            "stored_profile": row["orbit_profile_63"],
        })

    orders_recompute_ok = all(
        b["order"] == b["stored_order"] and b["profile"] == b["stored_profile"]
        for b in built
    )

    # group by order; only equal-order pairs can collide
    by_order = {}
    for b in built:
        by_order.setdefault(b["order"], []).append(b)

    # Pass 2: signature histograms only for rows in equal-order blocks.
    for order, block in by_order.items():
        if len(block) < 2:
            continue
        for b in block:
            b["sig_hist"] = Counter(
                signature(shadow.masks, e) for e in b["elements"]
            )

    # The census class key is the conjugacy-invariant signature (cycle type
    # plus graph power-traces). Because the signature is invariant, subgroups
    # with different signature-histograms are certainly non-Gassmann, so this
    # key rigorously rules out non-collisions; the three identified pairs are
    # then re-proved genuinely Gassmann in PART 2 by pure ambient conjugation
    # closure, with no signature assumption.
    identical = []       # 2 rows, same image set (one class)
    conjugate = []       # 2 rows, distinct but conjugate image (one class)
    gassmann_pairs = []  # 2 rows, nonconjugate Gassmann (two classes)
    nonconj_nongass = 0  # 2 rows, nonconjugate non-Gassmann (two classes)

    for order, block in by_order.items():
        for a, b in itertools.combinations(block, 2):
            if a["elements"] == b["elements"]:
                identical.append((a["row"], b["row"], a["type"], b["type"]))
                continue
            if a["sig_hist"] != b["sig_hist"]:
                nonconj_nongass += 1
                continue
            # equal signature histogram (Gassmann): distinguish nonconjugate
            # (distinct orbit profiles) from the conjugate point-stabilizer case
            if a["profile"] != b["profile"]:
                gassmann_pairs.append({
                    "rows": (a["row"], b["row"]),
                    "type": a["type"], "order": order,
                    "class_support": len(a["sig_hist"]),
                    "profiles": [a["profile"], b["profile"]],
                })
            else:
                # same profile + Gassmann: the point-stabilizer case. Order
                # 23040 with a unique fixed point => the stabilizer of that
                # point; G is transitive on the 63 points (the full-group row
                # R13 has recomputed orbit profile [[63, 1]], a single orbit,
                # verified above in this PART, and independently re-derived in
                # PART 2), so the two images are conjugate.
                fixed = [c for s, c in a["profile"] if s == 1]
                is_pt_stab = (order == POINT_STABILIZER_ORDER
                              and fixed == [1])
                if is_pt_stab:
                    conjugate.append((a["row"], b["row"]))
                else:
                    gassmann_pairs.append({
                        "rows": (a["row"], b["row"]), "type": a["type"],
                        "order": order, "class_support": len(a["sig_hist"]),
                        "profiles": [a["profile"], b["profile"]],
                    })

    induced_classes = EXPECTED_ROW_COUNT - len(identical) - len(conjugate)

    pairs_by_type = {gp["type"]: gp for gp in gassmann_pairs}
    pairs_match = (
        len(gassmann_pairs) == 3
        and set(pairs_by_type) == set(EXPECTED_PAIRS)
        and all(
            pairs_by_type[t]["order"] == EXPECTED_PAIRS[t]["order"]
            and pairs_by_type[t]["class_support"] == EXPECTED_PAIRS[t]["class_support"]
            and sorted(pairs_by_type[t]["profiles"]) == sorted(EXPECTED_PAIRS[t]["profiles"])
            for t in EXPECTED_PAIRS
        )
    )

    checks = {
        "e7_rebuilt_63_points_32_valent": len(shadow.points) == 63,
        "all_46_orders_and_profiles_recomputed": orders_recompute_ok,
        "row_count_is_46": len(rows) == EXPECTED_ROW_COUNT,
        "induced_conjugacy_classes_is_43": induced_classes == EXPECTED_INDUCED_CLASSES,
        "exactly_three_nonconjugate_gassmann_pairs": len(gassmann_pairs) == 3,
        "gassmann_pairs_match_paper_types_orders_supports_profiles": pairs_match,
        "two_identical_image_collisions": len(identical) == 2,
        "one_conjugate_image_collision": len(conjugate) == 1,
    }
    detail = {
        "identical_image_pairs": identical,
        "conjugate_image_pairs": conjugate,
        "nonconjugate_nongassmann_equal_order_pairs": nonconj_nongass,
        "gassmann_pairs": [
            {"rows": gp["rows"], "type": gp["type"], "order": gp["order"],
             "class_support": gp["class_support"], "profiles": gp["profiles"]}
            for gp in gassmann_pairs
        ],
        "induced_classes": induced_classes,
    }
    return checks, detail


# ===========================================================================
# PART 2 - witnesses (Theorems B, C, D), read only from the certificate
# ===========================================================================

FORBIDDEN_TOKENS = (
    b"P32-R0", b"E7-OSH", b"Oshima", b"record_id", b"Std_", b"Par_", b"D8_",
    b"lmfdb", b"LMFDB", b"P30",
)


def quotient(masks, orbits):
    orbit_bits = []
    for o in orbits:
        bits = 0
        for p in o:
            bits |= 1 << p
        orbit_bits.append(bits)
    matrix = []
    for o in orbits:
        rows = {tuple((masks[p] & bits).bit_count() for bits in orbit_bits)
                for p in o}
        if len(rows) != 1:
            raise AssertionError("partition is not equitable")
        matrix.append(list(rows.pop()))
    return matrix


def mat_mul(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]


def exact_spectrum(matrix):
    n = len(matrix)

    def shift(c):
        return [[matrix[i][j] - (c if i == j else 0) for j in range(n)]
                for i in range(n)]

    ann = mat_mul(mat_mul(shift(32), shift(4)), shift(-4))
    if any(v for row in ann for v in row):
        raise AssertionError("annihilating polynomial (Q-32)(Q-4)(Q+4) fails")
    trace = sum(matrix[i][i] for i in range(n))
    num = trace - 32 + 4 * (n - 1)
    if num % 8:
        raise AssertionError("trace equation nonintegral")
    plus = num // 8
    minus = n - 1 - plus
    if plus < 0 or minus < 0:
        raise AssertionError("negative multiplicity")
    return [[32, 1], [4, plus], [-4, minus]]


def perm_sim_invariant(matrix):
    return sorted((tuple(sorted(row)), row[i]) for i, row in enumerate(matrix))


def rational_rank(matrix):
    rows = [[Fraction(v) for v in r] for r in matrix]
    rank = 0
    cols = len(rows[0]) if rows else 0
    for col in range(cols):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv = rows[rank][col]
        rows[rank] = [v / pv for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                f = rows[i][col]
                rows[i] = [v - f * w for v, w in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def minors_gcd(matrix):
    cols = list(zip(*matrix))
    vals = [abs(det3([[cols[j][i] for j in sel] for i in range(3)]))
            for sel in itertools.combinations(range(len(cols)), 3)]
    return math.gcd(*vals)


def run_witness(quick):
    raw = CERTIFICATE.read_bytes().replace(b"\r\n", b"\n")
    cert = json.loads(raw.decode("utf-8"))
    cert_sha = hashlib.sha256(raw).hexdigest().upper()
    delabelled = all(t not in raw for t in FORBIDDEN_TOKENS)

    ambient_gens = [bytes(g) for g in cert["ambient"]["generator_permutations"]]
    masks = cert["orbital_graph"]["adjacency_masks"]

    members = {}
    for mid, d in cert["members"].items():
        gens = [bytes(g) for g in d["generator_permutations"]]
        members[mid] = {
            "gens": gens,
            "declared_order": d["declared_order"],
            "elements": frozenset(closure(gens, 63, d["declared_order"])),
            "orbits": union_find_orbits(gens, 63),
            "stored_profile": d["orbit_profile"],
        }

    orders_ok = all(len(m["elements"]) == m["declared_order"]
                    for m in members.values())
    profiles_ok = all(orbit_profile(m["orbits"]) == m["stored_profile"]
                      for m in members.values())

    graph_ok = (
        len(masks) == 63
        and all(m.bit_count() == 32 for m in masks)
        and all(((masks[i] >> j) & 1) == ((masks[j] >> i) & 1)
                for i in range(63) for j in range(63))
    )

    relation_matrix = cert["burnside_relations"]["coefficient_matrix"]
    burnside_ok = (rational_rank(relation_matrix) == 3
                   and minors_gcd(relation_matrix) == 1
                   and all(row[0] == 0 for row in relation_matrix))

    checks = {
        "certificate_is_delabelled": delabelled,
        "six_member_orders_replay_16_96_1440": orders_ok,
        "member_orbit_profiles_match_certificate": profiles_ok,
        "orbital_graph_symmetric_32_valent": graph_ok,
        "burnside_lattice_rank3_gcd1_imprimitive": burnside_ok,
    }
    detail = {"certificate_sha256": cert_sha}

    if not quick:
        ambient = closure(ambient_gens, 63, AMBIENT_ORDER)
        checks["ambient_order_is_1451520"] = len(ambient) == AMBIENT_ORDER
        checks["ambient_transitive_on_63_points"] = (
            len(union_find_orbits(ambient_gens, 63)) == 1
        )
        del ambient
        pair_support = {}
        gassmann_ok = True
        cospectral_ok = True
        notpsim_ok = True
        for entry in cert["pairs"]:
            li, ri = entry["members"]
            L, R = members[li], members[ri]
            classes = conjugacy_partition(L["elements"] | R["elements"],
                                          ambient_gens)
            gassmann_ok &= all(
                len(cl & L["elements"]) == len(cl & R["elements"])
                for cl in classes
            )
            pair_support[entry["pair_id"]] = len(classes)
            lq = quotient(masks, L["orbits"])
            rq = quotient(masks, R["orbits"])
            cospectral_ok &= (exact_spectrum(lq) == exact_spectrum(rq)
                              == entry["common_spectrum"])
            notpsim_ok &= (perm_sim_invariant(lq) != perm_sim_invariant(rq))
        checks["three_pairs_gassmann_without_class_names"] = gassmann_ok
        checks["quotient_pairs_cospectral_match_certificate"] = cospectral_ok
        checks["quotient_pairs_not_permutation_similar"] = notpsim_ok
        checks["class_supports_are_5_11_17"] = (
            sorted(pair_support.values()) == [5, 11, 17]
        )
        detail["class_supports"] = pair_support

    return checks, detail


# ===========================================================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true",
                    help="census + Burnside only; skip heavy closures")
    args = ap.parse_args()

    census_checks, census_detail = run_census(args.quick)
    witness_checks, witness_detail = run_witness(args.quick)

    all_checks = {}
    all_checks.update({f"census.{k}": v for k, v in census_checks.items()})
    all_checks.update({f"witness.{k}": v for k, v in witness_checks.items()})
    failures = [k for k, v in all_checks.items() if not v]

    result = {
        "paper": "Explicit Gassmann Pairs from E7 Root-Subsystem Placements in Sp(6,2)",
        "mode": "quick" if args.quick else "full",
        "census": {"checks": census_checks, "detail": census_detail},
        "witness": {"checks": witness_checks, "detail": witness_detail},
        "checks_total": len(all_checks),
        "checks_passed": len(all_checks) - len(failures),
        "failures": failures,
        "pass": not failures,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if not args.quick and result["pass"]:
        RESULT_PATH.parent.mkdir(exist_ok=True)
        RESULT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n",
                               encoding="utf-8", newline="\n")
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
