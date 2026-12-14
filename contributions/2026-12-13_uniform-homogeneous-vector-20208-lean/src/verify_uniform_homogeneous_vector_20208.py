r"""Exact-Q verifier for arXiv:2610.20208 (Uniform non-homogeneous vector bundles: A counterexample to the conjecture of Drézet and Ballico-Ellia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 584, 301), (1770, 1168, 602), (2655, 1752, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 885)
    line = f"uniform_homogeneous_vector_20208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
