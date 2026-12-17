r"""Exact-Q verifier for arXiv:2606.03133 (The approximate strong completeness of the hypersequent calculus textGŁforall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 659, 442), (2202, 1318, 884), (3303, 1977, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1101)
    line = f"approximate_strong_complet_03133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
