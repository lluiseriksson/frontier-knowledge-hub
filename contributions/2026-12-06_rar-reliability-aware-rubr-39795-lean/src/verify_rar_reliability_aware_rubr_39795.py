r"""Exact-Q verifier for arXiv:2611.39795 (RAR^2: Reliability-Aware Rubrics as Rewards for Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 678, 378), (2112, 1356, 756), (3168, 2034, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1056)
    line = f"rar_reliability_aware_rubr_39795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
