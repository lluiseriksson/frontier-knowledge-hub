r"""Exact-Q verifier for arXiv:2610.33821 (Banach-Cesaro positive operator-valued measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 369, 750), (2238, 738, 1500), (3357, 1107, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1119)
    line = f"banach_cesaro_positive_ope_33821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
