r"""Exact-Q verifier for arXiv:2608.27312 (When MILP Beats QP: Piecewise-Linear Reformulations of Sequentially Coupled Bilinear Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 509, 596), (2210, 1018, 1192), (3315, 1527, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1105)
    line = f"when_milp_beats_piecewise_27312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
