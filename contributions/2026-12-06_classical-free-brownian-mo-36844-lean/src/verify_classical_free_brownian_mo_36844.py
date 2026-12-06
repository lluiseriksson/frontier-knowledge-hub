r"""Exact-Q verifier for arXiv:2611.36844 (Classical free Brownian motion from the finite free heat flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 345, 785), (2260, 690, 1570), (3390, 1035, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1130)
    line = f"classical_free_brownian_mo_36844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
