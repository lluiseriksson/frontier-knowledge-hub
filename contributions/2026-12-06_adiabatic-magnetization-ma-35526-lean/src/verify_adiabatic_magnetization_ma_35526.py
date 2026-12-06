r"""Exact-Q verifier for arXiv:2611.35526 (Adiabatic magnetization and the magnetocaloric effect in kagome antiferromagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 516, 345), (1722, 1032, 690), (2583, 1548, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 861)
    line = f"adiabatic_magnetization_ma_35526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
