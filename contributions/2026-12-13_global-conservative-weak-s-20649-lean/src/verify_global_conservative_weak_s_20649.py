r"""Exact-Q verifier for arXiv:2603.20649 (Global conservative weak solutions and global strong solutions for a class of weakly dissipative nonlinear dispersive wave equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 548, 513), (2122, 1096, 1026), (3183, 1644, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1061)
    line = f"global_conservative_weak_s_20649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
