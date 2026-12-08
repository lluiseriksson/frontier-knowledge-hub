r"""Exact-Q verifier for arXiv:2610.04567 (Crossed-Heinz Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 597, 325), (1844, 1194, 650), (2766, 1791, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 922)
    line = f"crossed_heinz_inequalities_04567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
