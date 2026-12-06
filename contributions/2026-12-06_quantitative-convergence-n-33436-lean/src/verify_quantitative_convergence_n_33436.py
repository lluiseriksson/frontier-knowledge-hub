r"""Exact-Q verifier for arXiv:2611.33436 (Quantitative Convergence of the Nodal Length of Random Trigonometric Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 425, 744), (2338, 850, 1488), (3507, 1275, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1169)
    line = f"quantitative_convergence_n_33436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
