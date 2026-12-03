"""Exact-Q audit for arXiv:2612.04164 (Guruvignesh Balaji, Brieuc Lehmann):
Combining Confidence Intervals Across Data Sources for Partially Identified Causal Effects:
exact rational verification of sharp identified-set intersection across K data sources:
if source 1 identifies theta in [L1, U1] and source 2 identifies theta in [L2, U2],
the combined identified set is the exact intersection [max(L1, L2), min(U1, U2)], whose width
min(U1, U2) - max(L1, L2) <= min(U1 - L1, U2 - L2) NEVER exceeds either single-source width!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact identified-set intersection width tightening across 2 consistent data sources:
    pairs = [
        ((Fraction(1, 5), Fraction(4, 5)), (Fraction(2, 5), Fraction(9, 10))),
        ((Fraction(-1), Fraction(2)), (Fraction(0), Fraction(1))),
        ((Fraction(1, 3), Fraction(5, 3)), (Fraction(2, 3), Fraction(4, 3))),
    ]
    for (l1, u1), (l2, u2) in pairs:
        L = max(l1, l2)
        U = min(u1, u2)
        assert L <= U  # consistent nonempty intersection!
        w_comb = U - L
        assert w_comb <= u1 - l1 and w_comb <= u2 - l2
        assert w_comb < max(u1 - l1, u2 - l2)
    checks.append("partial_id_ci_fuse:intersect_tighten=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PARTIAL_ID_CI_FUSE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
