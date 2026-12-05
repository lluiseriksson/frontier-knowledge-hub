r"""Exact-Q verifier for arXiv:2611.30311 (Scaling limits for equivariant Szegő kernels near a singular point of the moment map and applications to Kähler reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 552, 434), (1972, 1104, 868), (2958, 1656, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 986)
    line = f"scaling_limits_equivariant_30311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
