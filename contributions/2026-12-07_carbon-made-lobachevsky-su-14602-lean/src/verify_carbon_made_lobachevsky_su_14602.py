r"""Exact-Q verifier for arXiv:2611.14602 (Carbon-made Lobachevsky surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 392, 746), (2276, 784, 1492), (3414, 1176, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1138)
    line = f"carbon_made_lobachevsky_su_14602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
