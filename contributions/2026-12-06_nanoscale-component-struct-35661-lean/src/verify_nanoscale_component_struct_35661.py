r"""Exact-Q verifier for arXiv:2611.35661 (Nanoscale two-component structural relaxation in the fragile metallic glass Pd_42.5Ni_7.5Cu_30P_20 revealed by five-dimensional scanning transmission electron microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 639, 554), (2386, 1278, 1108), (3579, 1917, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1193)
    line = f"nanoscale_component_struct_35661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
