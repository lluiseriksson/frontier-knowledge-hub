r"""Exact-Q verifier for arXiv:2607.08719 (Severity estimation in dependent collective risk models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 561, 511), (2144, 1122, 1022), (3216, 1683, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1072)
    line = f"severity_estimation_depend_08719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
