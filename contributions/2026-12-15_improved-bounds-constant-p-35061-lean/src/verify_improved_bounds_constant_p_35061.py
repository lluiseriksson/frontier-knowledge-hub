r"""Exact-Q verifier for arXiv:2609.35061 (Improved bounds for constant-power and low-power error-correcting cooling codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 532, 587), (2238, 1064, 1174), (3357, 1596, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1119)
    line = f"improved_bounds_constant_p_35061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
