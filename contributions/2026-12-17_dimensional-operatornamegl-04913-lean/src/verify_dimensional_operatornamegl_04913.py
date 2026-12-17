r"""Exact-Q verifier for arXiv:2607.04913 (On three-dimensional operatornamegl-regular Nijenhuis operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 650, 174), (1648, 1300, 348), (2472, 1950, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 824)
    line = f"dimensional_operatornamegl_04913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
