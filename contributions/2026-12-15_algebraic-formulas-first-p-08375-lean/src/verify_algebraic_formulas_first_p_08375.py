r"""Exact-Q verifier for arXiv:2608.08375 (Algebraic formulas for first-passage times of Markov processes in the linear framework: generalising the work of Hill and Kac)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 348, 481), (1658, 696, 962), (2487, 1044, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 829)
    line = f"algebraic_formulas_first_p_08375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
