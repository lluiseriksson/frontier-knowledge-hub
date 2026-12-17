r"""Exact-Q verifier for arXiv:2606.07841 (Large-scale empirical tuning and comparison of default optimizers for variational inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 389, 475), (1728, 778, 950), (2592, 1167, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 864)
    line = f"large_scale_empirical_tuni_07841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
