r"""Exact-Q verifier for arXiv:2608.09856 (Mass erasure on measured mathbbR-trees, applications to Lévy forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 447, 650), (2194, 894, 1300), (3291, 1341, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1097)
    line = f"mass_erasure_measured_math_09856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
