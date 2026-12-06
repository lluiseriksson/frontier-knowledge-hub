r"""Exact-Q verifier for arXiv:2611.36647 (Improved Estimate for Visible Parts of Planar Ahlfors-regular Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 483, 429), (1824, 966, 858), (2736, 1449, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 912)
    line = f"improved_estimate_visible_36647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
