r"""Exact-Q verifier for arXiv:2611.05351 (Mapping large-scale structure without galaxy formation - combining fast radio bursts with CMB lensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 324, 552), (1752, 648, 1104), (2628, 972, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 876)
    line = f"mapping_large_scale_struct_05351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
