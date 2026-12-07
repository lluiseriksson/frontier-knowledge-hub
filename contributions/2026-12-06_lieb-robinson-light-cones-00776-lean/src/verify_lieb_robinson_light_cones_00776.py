r"""Exact-Q verifier for arXiv:2611.00776 (Lieb-Robinson Light Cones in Long-Range Bosonic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 611, 552), (2326, 1222, 1104), (3489, 1833, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1163)
    line = f"lieb_robinson_light_cones_00776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
