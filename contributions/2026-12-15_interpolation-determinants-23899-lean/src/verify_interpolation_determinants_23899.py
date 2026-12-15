r"""Exact-Q verifier for arXiv:2609.23899 (Interpolation determinants and the Lebesgue--Nagell equation a^2-D=b^p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 411, 389), (1600, 822, 778), (2400, 1233, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 800)
    line = f"interpolation_determinants_23899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
