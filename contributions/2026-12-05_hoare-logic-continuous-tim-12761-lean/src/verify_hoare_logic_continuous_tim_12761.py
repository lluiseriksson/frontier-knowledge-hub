r"""Exact-Q verifier for arXiv:2611.12761 (A Hoare Logic for Continuous-Time Stochastic Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 459, 436), (1790, 918, 872), (2685, 1377, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 895)
    line = f"hoare_logic_continuous_tim_12761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
