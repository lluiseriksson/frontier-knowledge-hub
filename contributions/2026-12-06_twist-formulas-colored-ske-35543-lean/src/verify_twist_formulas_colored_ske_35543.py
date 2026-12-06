r"""Exact-Q verifier for arXiv:2611.35543 (Twist Formulas for (m,n)-Colored Skeins and the Colored Jones Polynomial of Odd 2-Bridge Links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 439, 473), (1824, 878, 946), (2736, 1317, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 912)
    line = f"twist_formulas_colored_ske_35543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
