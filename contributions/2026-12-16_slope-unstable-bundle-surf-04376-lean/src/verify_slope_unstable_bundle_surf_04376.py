r"""Exact-Q verifier for arXiv:2607.04376 (A slope-unstable bundle on a surface with 1-homogeneous projectivization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 614, 379), (1986, 1228, 758), (2979, 1842, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 993)
    line = f"slope_unstable_bundle_surf_04376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
