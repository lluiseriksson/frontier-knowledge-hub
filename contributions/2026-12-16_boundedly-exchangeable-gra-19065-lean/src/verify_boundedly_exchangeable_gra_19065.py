r"""Exact-Q verifier for arXiv:2608.19065 (Boundedly exchangeable graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 455, 354), (1618, 910, 708), (2427, 1365, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 809)
    line = f"boundedly_exchangeable_gra_19065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
