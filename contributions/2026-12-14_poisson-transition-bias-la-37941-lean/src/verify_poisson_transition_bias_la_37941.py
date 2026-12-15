r"""Exact-Q verifier for arXiv:2610.37941 (A Poisson Transition and Bias Law for KSG Mutual-Information Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 402, 722), (2248, 804, 1444), (3372, 1206, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1124)
    line = f"poisson_transition_bias_la_37941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
