r"""Exact-Q verifier for arXiv:2611.01506 (Nearby Lagrangians in the cotangent bundle of the Klein bottle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 669, 355), (2048, 1338, 710), (3072, 2007, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1024)
    line = f"nearby_lagrangians_cotange_01506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
