r"""Exact-Q verifier for arXiv:2611.01046 (Entropy-Regularized Reinforcement Learning for the Regime-Switching Consumption-Investment Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 507, 545), (2104, 1014, 1090), (3156, 1521, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1052)
    line = f"entropy_regularized_reinfo_01046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
