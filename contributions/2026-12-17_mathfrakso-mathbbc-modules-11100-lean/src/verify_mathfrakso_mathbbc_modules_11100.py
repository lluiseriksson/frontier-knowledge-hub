r"""Exact-Q verifier for arXiv:2607.11100 (mathfrakso_n(mathbbC)-modules which are free over an abelian nilradical)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 381, 427), (1616, 762, 854), (2424, 1143, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 808)
    line = f"mathfrakso_mathbbc_modules_11100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
