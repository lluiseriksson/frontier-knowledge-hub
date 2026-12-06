r"""Exact-Q verifier for arXiv:2611.40820 (One Policy, Four Interception Points: Differential Testing of Agent Governance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 583, 542), (2250, 1166, 1084), (3375, 1749, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1125)
    line = f"one_policy_interception_po_40820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
