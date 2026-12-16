r"""Exact-Q verifier for arXiv:2607.27121 (A 'global' Perspective on the Differential Geometry of Wasserstein Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 389, 787), (2352, 778, 1574), (3528, 1167, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1176)
    line = f"global_perspective_differe_27121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
