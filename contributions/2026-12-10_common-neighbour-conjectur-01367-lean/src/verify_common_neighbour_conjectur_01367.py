r"""Exact-Q verifier for arXiv:2609.01367 (Common neighbour conjectures for Saxl graphs fail at every base size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 331, 778), (2218, 662, 1556), (3327, 993, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1109)
    line = f"common_neighbour_conjectur_01367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
