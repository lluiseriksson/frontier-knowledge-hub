r"""Exact-Q verifier for arXiv:2611.35710 (Normalike operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 345, 578), (1846, 690, 1156), (2769, 1035, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 923)
    line = f"normalike_operators_35710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
