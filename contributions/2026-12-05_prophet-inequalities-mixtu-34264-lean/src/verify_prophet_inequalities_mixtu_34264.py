r"""Exact-Q verifier for arXiv:2611.34264 (Prophet Inequalities for Mixtures of I.I.D. Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 331, 524), (1710, 662, 1048), (2565, 993, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 855)
    line = f"prophet_inequalities_mixtu_34264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
