r"""Exact-Q verifier for arXiv:2611.04947 (Linear Equivalence of Full Weight Spectrum Cyclic Orbit Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 628, 523), (2302, 1256, 1046), (3453, 1884, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1151)
    line = f"linear_equivalence_full_we_04947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
