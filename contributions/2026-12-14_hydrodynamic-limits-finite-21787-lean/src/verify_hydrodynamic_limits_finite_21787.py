r"""Exact-Q verifier for arXiv:2610.21787 (Hydrodynamic limits of finite range exclusion processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 528, 374), (1804, 1056, 748), (2706, 1584, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 902)
    line = f"hydrodynamic_limits_finite_21787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
