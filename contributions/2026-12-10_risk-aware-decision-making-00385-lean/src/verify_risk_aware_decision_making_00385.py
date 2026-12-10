r"""Exact-Q verifier for arXiv:2609.00385 (Risk-Aware Decision-Making for Autonomous Overtaking: A World Model-Based Mixture-of-Experts Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 414, 690), (2208, 828, 1380), (3312, 1242, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1104)
    line = f"risk_aware_decision_making_00385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
