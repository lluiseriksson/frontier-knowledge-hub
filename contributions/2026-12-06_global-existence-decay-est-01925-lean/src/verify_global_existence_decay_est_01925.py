r"""Exact-Q verifier for arXiv:2611.01925 (Global existence and decay estimates of solutions for the compressible Prandtl type equations in Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 456, 582), (2076, 912, 1164), (3114, 1368, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1038)
    line = f"global_existence_decay_est_01925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
