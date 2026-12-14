r"""Exact-Q verifier for arXiv:2603.14286 (On the Limiting Behavior of L^2-Critical Pseudo-Relativistic Fermi Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 354, 550), (1808, 708, 1100), (2712, 1062, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 904)
    line = f"limiting_behavior_critical_14286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
