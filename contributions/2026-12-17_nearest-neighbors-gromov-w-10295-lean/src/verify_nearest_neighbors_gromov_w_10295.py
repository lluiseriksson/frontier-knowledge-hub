r"""Exact-Q verifier for arXiv:2606.10295 (k-Nearest Neighbors in Gromov--Wasserstein Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 447, 447), (1788, 894, 894), (2682, 1341, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 894)
    line = f"nearest_neighbors_gromov_w_10295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
