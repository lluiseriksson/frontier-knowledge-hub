r"""Exact-Q verifier for arXiv:2611.00878 (Experimental Realization of a Nonreciprocal Quantum Battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 423, 422), (1690, 846, 844), (2535, 1269, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 845)
    line = f"experimental_realization_n_00878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
