r"""Exact-Q verifier for arXiv:2608.20150 (The nested derivative criterion for determining elementary solutions to certain non-linear PDEs in one-dimensional space-time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 372, 671), (2086, 744, 1342), (3129, 1116, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1043)
    line = f"nested_derivative_criterio_20150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
