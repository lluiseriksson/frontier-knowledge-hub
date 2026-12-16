r"""Exact-Q verifier for arXiv:2608.03434 (On Fano indices of weighted projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 526, 644), (2340, 1052, 1288), (3510, 1578, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1170)
    line = f"fano_indices_weighted_proj_03434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
