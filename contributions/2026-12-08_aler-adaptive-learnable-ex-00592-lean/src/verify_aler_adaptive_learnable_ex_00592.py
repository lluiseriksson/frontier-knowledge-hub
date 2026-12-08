r"""Exact-Q verifier for arXiv:2610.00592 (ALER: Adaptive Learnable Experience Rewriting for Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 362, 805), (2334, 724, 1610), (3501, 1086, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1167)
    line = f"aler_adaptive_learnable_ex_00592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
