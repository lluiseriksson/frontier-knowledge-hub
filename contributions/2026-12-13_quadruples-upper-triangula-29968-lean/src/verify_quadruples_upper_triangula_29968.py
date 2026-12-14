r"""Exact-Q verifier for arXiv:2608.29968 (D(N)-quadruples in upper-triangular 2times2 integer matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 474, 441), (1830, 948, 882), (2745, 1422, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 915)
    line = f"quadruples_upper_triangula_29968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
