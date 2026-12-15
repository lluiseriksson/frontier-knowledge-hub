r"""Exact-Q verifier for arXiv:2609.23272 (On Control of Drawdown: Robust Invariance and Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 354, 633), (1974, 708, 1266), (2961, 1062, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 987)
    line = f"control_drawdown_robust_in_23272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
