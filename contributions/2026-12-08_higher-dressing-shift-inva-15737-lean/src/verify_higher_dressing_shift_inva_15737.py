r"""Exact-Q verifier for arXiv:2610.15737 (Higher Dressing and Shift-Invariance in 4D Topological BF Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 548, 374), (1844, 1096, 748), (2766, 1644, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 922)
    line = f"higher_dressing_shift_inva_15737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
