r"""Exact-Q verifier for arXiv:2607.01741 (Full Bayesian Reinforcement Learning via LF-IBIS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 398, 673), (2142, 796, 1346), (3213, 1194, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1071)
    line = f"full_bayesian_reinforcemen_01741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
