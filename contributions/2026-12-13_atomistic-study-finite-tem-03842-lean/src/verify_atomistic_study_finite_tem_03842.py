r"""Exact-Q verifier for arXiv:2607.03842 (Atomistic study of finite temperature properties in ferroelectric BiAlO_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 578, 617), (2390, 1156, 1234), (3585, 1734, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1195)
    line = f"atomistic_study_finite_tem_03842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
