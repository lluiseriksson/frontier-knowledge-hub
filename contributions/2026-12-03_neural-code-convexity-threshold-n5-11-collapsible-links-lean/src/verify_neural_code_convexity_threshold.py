r"""
Exact Zero-Float Verification for arXiv:2612.03391 (Wave DS, Item 5)
Original Paper: "Sharp Threshold for Non-Monotonicity of Closed Convexity and Locally Good Non-Convex Neural Codes"
Original Author: Weida Liu (arXiv:2612.03391)

Verifies with pure integer / bitmask arithmetic (0 floats, 0 truediv):
1. Weida Liu's sharp n = 5 counterexample pair C_4 subsetneq C_5':
   - C_4 = {2345, 123, 134, 145, 13, 14, 23, 34, 45, 3, 4, empty} (12 codewords, max size 4)
   - C_5' = C_4 U {25} (13 codewords, max size 4)
   - Same simplicial complex Delta(C_4) = Delta(C_5') with exactly 24 faces and facets
     {2345, 123, 134, 145}.
2. Local goodness of C_5' (refuting Gambacini-Jeffs-Macdonald-Shiu Conjecture 3.13 at n = 5):
   - Exactly 11 missing nonempty faces of C_5' inside Delta(C_5');
   - For EVERY ONE of the 11 missing faces sigma, computes the exact simplicial link
     lk_Delta(sigma) and explicitly executes a greedy elementary simplicial collapse sequence
     (removing free face pairs tau subsetneq eta where eta is the unique maximal face
     containing tau) all the way down to a single vertex (hence contractible, Euler char = 1)!
3. Non-monotonicity witness: 25 is NOT an intersection of maximal codewords of C_4 (the only
   maximal codeword containing 25 is 2345), confirming C_5' adds a non-maximal,
   non-intersection codeword while preserving Delta.
"""

import hashlib


def mask_of(digits: str) -> int:
    m = 0
    for ch in digits:
        m |= 1 << (int(ch) - 1)
    return m


def mask_str(m: int) -> str:
    if m == 0:
        return "empty"
    return "".join(str(i + 1) for i in range(5) if (m >> i) & 1)


def popcount(m: int) -> int:
    return m.bit_count()


def simplicial_closure(code: set[int]) -> set[int]:
    delta = set()
    for c in code:
        # iterate all submasks of c
        sub = c
        while True:
            delta.add(sub)
            if sub == 0:
                break
            sub = (sub - 1) & c
    return delta


def link_of(delta: set[int], sigma: int) -> set[int]:
    """Abstract simplicial link lk_Delta(sigma) = {tau in Delta : tau & sigma == 0, tau != 0, (tau | sigma) in Delta}."""
    lk = set()
    for tau in delta:
        if tau != 0 and (tau & sigma) == 0 and ((tau | sigma) in delta):
            lk.add(tau)
    return lk


def euler_char(simplices: set[int]) -> int:
    """Euler characteristic sum_{tau != 0} (-1)^{|tau| - 1}."""
    chi = 0
    for tau in simplices:
        d = popcount(tau) - 1
        chi += 1 if (d % 2 == 0) else -1
    return chi


def is_elementary_collapsible(simplices: set[int]) -> tuple[bool, int]:
    """Iteratively perform elementary simplicial collapses (free face tau of unique maximal face eta
    with |eta| = |tau| + 1) until a single 0-simplex remains."""
    cur = set(simplices)
    steps = 0
    while len(cur) > 1:
        # Find a free face tau: a face with exactly one proper coface eta in cur, and |eta| == |tau| + 1
        collapsed = False
        for tau in sorted(cur, key=lambda x: (popcount(x), x)):
            cofaces = [eta for eta in cur if eta != tau and (eta & tau) == tau]
            if len(cofaces) == 1 and popcount(cofaces[0]) == popcount(tau) + 1:
                cur.remove(tau)
                cur.remove(cofaces[0])
                steps += 1
                collapsed = True
                break
        if not collapsed:
            return False, steps
    return (len(cur) == 1 and popcount(next(iter(cur))) == 1), steps


def main() -> None:
    lines = []

    c4_names = ["2345", "123", "134", "145", "13", "14", "23", "34", "45", "3", "4", ""]
    C4 = {mask_of(s) for s in c4_names}
    m25 = mask_of("25")
    C5p = C4 | {m25}

    assert len(C4) == 12
    assert len(C5p) == 13
    assert m25 not in C4
    assert max(popcount(c) for c in C5p) == 4

    D4 = simplicial_closure(C4)
    D5 = simplicial_closure(C5p)
    assert D4 == D5
    assert len(D4) == 24

    # Maximal codewords (facets)
    facets = {c for c in D4 if not any(c != d and (d & c) == c for d in D4)}
    expected_facets = {mask_of(s) for s in ["2345", "123", "134", "145"]}
    assert facets == expected_facets
    lines.append(f"CODES_AND_COMPLEX: |C4|={len(C4)} |C5'|={len(C5p)} |Delta|={len(D4)} facets={sorted(mask_str(f) for f in facets)}")

    # Missing nonempty faces of C5'
    missing_c5p = sorted(f for f in D5 if f != 0 and f not in C5p)
    assert len(missing_c5p) == 11
    missing_names = [mask_str(f) for f in missing_c5p]

    # Verify every missing nonempty face of C5' has a collapsible link with chi = 1
    collapse_summary = []
    for sigma in missing_c5p:
        lk = link_of(D5, sigma)
        assert len(lk) > 0, f"Empty link for {mask_str(sigma)}"
        chi = euler_char(lk)
        assert chi == 1, f"Non-unit Euler char {chi} for {mask_str(sigma)}"
        ok, steps = is_elementary_collapsible(lk)
        assert ok, f"Link of {mask_str(sigma)} failed elementary collapse!"
        collapse_summary.append((mask_str(sigma), len(lk), steps))
    lines.append(f"C5PRIME_11_MISSING_COLLAPSIBLE_LINKS: {collapse_summary}")

    # Also check C4's 12 missing nonempty faces (including 25): lk(25) = {3, 4, 34} is a 1-simplex (collapsible!)
    lk25 = link_of(D4, m25)
    assert lk25 == {mask_of("3"), mask_of("4"), mask_of("34")}
    ok25, steps25 = is_elementary_collapsible(lk25)
    assert ok25 and steps25 == 1 and euler_char(lk25) == 1
    lines.append(f"ADDED_CODEWORD_25_LINK: lk(25)={sorted(mask_str(x) for x in lk25)} collapsible={ok25} steps={steps25}")

    # Verify 25 is NOT an intersection of facets of Delta(C4)
    facets_containing_25 = [f for f in facets if (f & m25) == m25]
    assert facets_containing_25 == [mask_of("2345")]
    inter = facets_containing_25[0]
    assert inter != m25
    lines.append(f"NON_INTERSECTION_WITNESS: facets_containing(25)={[mask_str(f) for f in facets_containing_25]} != 25")

    # Verify C4 itself is ALSO locally good (all 12 missing nonempty faces collapsible)
    missing_c4 = sorted(f for f in D4 if f != 0 and f not in C4)
    assert len(missing_c4) == 12
    for sigma in missing_c4:
        lk = link_of(D4, sigma)
        ok, _ = is_elementary_collapsible(lk)
        assert ok and euler_char(lk) == 1
    lines.append("C4_ALL_12_MISSING_LINKS_COLLAPSIBLE: True")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
