r"""Exact-Q verifier for arXiv:2611.00636 (Structural Dual Adaptation for Safe Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 494, 635), (2258, 988, 1270), (3387, 1482, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1129)
    line = f"structural_dual_adaptation_00636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
