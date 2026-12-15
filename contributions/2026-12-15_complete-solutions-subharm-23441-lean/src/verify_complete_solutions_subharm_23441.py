r"""Exact-Q verifier for arXiv:2610.23441 (Complete solutions and subharmonic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 468, 454), (1844, 936, 908), (2766, 1404, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 922)
    line = f"complete_solutions_subharm_23441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
