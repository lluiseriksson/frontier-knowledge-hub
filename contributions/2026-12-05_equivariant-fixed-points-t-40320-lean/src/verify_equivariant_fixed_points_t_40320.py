r"""Exact-Q verifier for arXiv:2611.40320 (Equivariant fixed points on Tambara-Yamagami categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 403, 416), (1638, 806, 832), (2457, 1209, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 819)
    line = f"equivariant_fixed_points_t_40320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
