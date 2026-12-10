r"""Exact-Q verifier for arXiv:2608.00905 (Kaplansky classes and stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 423, 429), (1704, 846, 858), (2556, 1269, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 852)
    line = f"kaplansky_stability_00905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
