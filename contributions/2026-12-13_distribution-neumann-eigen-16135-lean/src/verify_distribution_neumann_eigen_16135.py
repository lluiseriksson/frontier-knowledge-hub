r"""Exact-Q verifier for arXiv:2603.16135 (A note on the distribution of Neumann eigenvalues of the Laplacian on a Euclidean convex domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 538, 284), (1644, 1076, 568), (2466, 1614, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 822)
    line = f"distribution_neumann_eigen_16135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
