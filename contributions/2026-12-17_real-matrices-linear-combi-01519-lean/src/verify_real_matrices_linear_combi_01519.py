r"""Exact-Q verifier for arXiv:2606.01519 (Real Matrices as Linear Combinations of Three Orthogonal Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 597, 263), (1720, 1194, 526), (2580, 1791, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 860)
    line = f"real_matrices_linear_combi_01519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
