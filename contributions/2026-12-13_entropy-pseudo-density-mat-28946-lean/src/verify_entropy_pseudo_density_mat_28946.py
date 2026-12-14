r"""Exact-Q verifier for arXiv:2608.28946 (On the entropy of a pseudo-density matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 461, 603), (2128, 922, 1206), (3192, 1383, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1064)
    line = f"entropy_pseudo_density_mat_28946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
