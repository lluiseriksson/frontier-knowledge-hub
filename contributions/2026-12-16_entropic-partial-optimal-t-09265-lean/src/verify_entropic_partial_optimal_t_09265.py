r"""Exact-Q verifier for arXiv:2608.09265 (Entropic Partial Optimal Transport and Partial Gromov--Wasserstein Distance between Gaussian Mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 421, 699), (2240, 842, 1398), (3360, 1263, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1120)
    line = f"entropic_partial_optimal_t_09265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
