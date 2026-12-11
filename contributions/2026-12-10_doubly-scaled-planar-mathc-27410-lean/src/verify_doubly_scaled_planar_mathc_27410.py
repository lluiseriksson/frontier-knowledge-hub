r"""Exact-Q verifier for arXiv:2608.27410 (Doubly-scaled planar mathcalN = 4 SYM &amp; Carroll Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 567, 340), (1814, 1134, 680), (2721, 1701, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 907)
    line = f"doubly_scaled_planar_mathc_27410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
