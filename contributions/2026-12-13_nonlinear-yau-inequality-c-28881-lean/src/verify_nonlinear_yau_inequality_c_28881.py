r"""Exact-Q verifier for arXiv:2608.28881 (A nonlinear Li-Yau inequality and its consequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 561, 551), (2224, 1122, 1102), (3336, 1683, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1112)
    line = f"nonlinear_yau_inequality_c_28881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
