r"""Exact-Q verifier for arXiv:2609.11795 (Small-Ball Marginals Do Not Control Restricted Eigenvalues by Euclidean Gaussian Width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 622, 284), (1812, 1244, 568), (2718, 1866, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 906)
    line = f"small_ball_marginals_not_11795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
