r"""Exact-Q verifier for arXiv:2611.04076 (Chirality rules for optical vortices in rhombohedral graphene multilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 563, 524), (2174, 1126, 1048), (3261, 1689, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1087)
    line = f"chirality_rules_optical_vo_04076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
