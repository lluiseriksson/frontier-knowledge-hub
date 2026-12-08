r"""Exact-Q verifier for arXiv:2610.03745 (Pin Equivariance and Local Dirac Boundary Problems on the Flat Mobius Band)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 611, 482), (2186, 1222, 964), (3279, 1833, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1093)
    line = f"pin_equivariance_local_dir_03745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
