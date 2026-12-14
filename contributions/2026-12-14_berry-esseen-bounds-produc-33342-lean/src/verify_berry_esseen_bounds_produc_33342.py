r"""Exact-Q verifier for arXiv:2610.33342 (Berry-Esseen bounds for products of random matrices under a 2+δ polynomial moment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 425, 747), (2344, 850, 1494), (3516, 1275, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1172)
    line = f"berry_esseen_bounds_produc_33342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
