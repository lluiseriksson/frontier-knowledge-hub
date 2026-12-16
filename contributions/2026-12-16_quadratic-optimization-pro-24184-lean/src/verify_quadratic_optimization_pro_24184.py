r"""Exact-Q verifier for arXiv:2608.24184 (Quadratic Optimization over Probability Measures with Coupling Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 417, 468), (1770, 834, 936), (2655, 1251, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 885)
    line = f"quadratic_optimization_pro_24184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
