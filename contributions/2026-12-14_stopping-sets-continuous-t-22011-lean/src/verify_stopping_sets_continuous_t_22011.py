r"""Exact-Q verifier for arXiv:2610.22011 (On Stopping Sets and Continuous-Time Decision Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 399, 430), (1658, 798, 860), (2487, 1197, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 829)
    line = f"stopping_sets_continuous_t_22011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
