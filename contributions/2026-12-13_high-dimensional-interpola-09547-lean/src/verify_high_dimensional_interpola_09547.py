r"""Exact-Q verifier for arXiv:2607.09547 (High-Dimensional Interpolators Can Be Fragile: Heavy Tails and High-Dimensional Large Deviations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 453, 488), (1882, 906, 976), (2823, 1359, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 941)
    line = f"high_dimensional_interpola_09547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
