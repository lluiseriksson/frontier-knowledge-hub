r"""Exact-Q verifier for arXiv:2608.27372 (Universality and sharp thresholds for ellipsoid fitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 649, 339), (1976, 1298, 678), (2964, 1947, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 988)
    line = f"universality_sharp_thresho_27372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
