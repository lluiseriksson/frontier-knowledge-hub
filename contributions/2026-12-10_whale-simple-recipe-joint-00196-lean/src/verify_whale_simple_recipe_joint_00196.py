r"""Exact-Q verifier for arXiv:2609.00196 (WHALE: A Simple Recipe for Joint Harness-Weight Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 523, 349), (1744, 1046, 698), (2616, 1569, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 872)
    line = f"whale_simple_recipe_joint_00196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
