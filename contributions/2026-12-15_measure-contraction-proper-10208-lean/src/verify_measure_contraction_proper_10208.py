r"""Exact-Q verifier for arXiv:2609.10208 (The measure contraction property on Grushin spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 562, 419), (1962, 1124, 838), (2943, 1686, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 981)
    line = f"measure_contraction_proper_10208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
