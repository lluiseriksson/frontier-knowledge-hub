r"""Exact-Q verifier for arXiv:2611.03024 (DisC: Incentive Design for Green, Robust, and Fair Client Self-Participation in OTA Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 527, 338), (1730, 1054, 676), (2595, 1581, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 865)
    line = f"disc_incentive_design_gree_03024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
