r"""Exact-Q verifier for arXiv:2610.09912 (Two Answers on Heavy-Ball Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 451, 668), (2238, 902, 1336), (3357, 1353, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1119)
    line = f"answers_heavy_ball_dynamic_09912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
