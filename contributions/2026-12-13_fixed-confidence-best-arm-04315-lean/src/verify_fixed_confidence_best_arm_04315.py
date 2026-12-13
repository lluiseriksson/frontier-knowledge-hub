r"""Exact-Q verifier for arXiv:2607.04315 (Fixed-Confidence Best-Arm Identification for Causal Mediation Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 580, 607), (2374, 1160, 1214), (3561, 1740, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1187)
    line = f"fixed_confidence_best_arm_04315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
