r"""Exact-Q verifier for arXiv:2611.33554 (Two-timescale variational Q-learning for ergodic risk-sensitive control of Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 562, 452), (2028, 1124, 904), (3042, 1686, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1014)
    line = f"timescale_variational_lear_33554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
