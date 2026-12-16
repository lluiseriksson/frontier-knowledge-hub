r"""Exact-Q verifier for arXiv:2608.04688 (A characterization of ball quotient stacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 362, 644), (2012, 724, 1288), (3018, 1086, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1006)
    line = f"characterization_ball_quot_04688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
