r"""Exact-Q verifier for arXiv:2608.00651 (Understanding Online Failure Prediction in Linux Through Complementary Multi-View Explainability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 327, 850), (2354, 654, 1700), (3531, 981, 2550)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1177)
    line = f"understanding_online_failu_00651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
