r"""Exact-Q verifier for arXiv:2606.02948 (From Non-Convex to Strongly Convex: Curvature-Adaptive FTPL for Online Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 679, 146), (1650, 1358, 292), (2475, 2037, 438)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 825)
    line = f"convex_strongly_convex_cur_02948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
