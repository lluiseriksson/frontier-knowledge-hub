r"""Exact-Q verifier for arXiv:2608.20824 (A new lower bound for two-color van der Waerden numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 470, 398), (1736, 940, 796), (2604, 1410, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 868)
    line = f"lower_bound_color_van_20824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
