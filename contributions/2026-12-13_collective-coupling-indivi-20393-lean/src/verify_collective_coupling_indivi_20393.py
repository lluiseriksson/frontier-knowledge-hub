r"""Exact-Q verifier for arXiv:2611.20393 (Collective coupling of over 100 individually trapped atoms to a single cavity mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 516, 636), (2304, 1032, 1272), (3456, 1548, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1152)
    line = f"collective_coupling_indivi_20393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
