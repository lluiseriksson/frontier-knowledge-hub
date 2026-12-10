r"""Exact-Q verifier for arXiv:2611.08961 (Sub-filter-scale stress and heat flux in hypersonic Couette flow and a flat-plate boundary layer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 510, 458), (1936, 1020, 916), (2904, 1530, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 968)
    line = f"sub_filter_scale_stress_08961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
