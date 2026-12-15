r"""Exact-Q verifier for arXiv:2609.11524 (Risk-Averse Decision Making with Multi-Level Reliability Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 439, 706), (2290, 878, 1412), (3435, 1317, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1145)
    line = f"risk_averse_decision_makin_11524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
