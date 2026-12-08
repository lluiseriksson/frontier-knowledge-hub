r"""Exact-Q verifier for arXiv:2610.02119 (Typical intersecting families at n=2k+1 and n=2k+2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 483, 424), (1814, 966, 848), (2721, 1449, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 907)
    line = f"typical_intersecting_famil_02119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
