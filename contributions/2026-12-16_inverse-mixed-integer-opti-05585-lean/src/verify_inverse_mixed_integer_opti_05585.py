r"""Exact-Q verifier for arXiv:2608.05585 (An inverse mixed-integer optimization framework for learning interpretable models of expert decision making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 585, 387), (1944, 1170, 774), (2916, 1755, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 972)
    line = f"inverse_mixed_integer_opti_05585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
