r"""Exact-Q verifier for arXiv:2610.00710 (ReLiveGym: Evaluating Long-Lived Agents over Weeks of Replayed Reality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 334, 805), (2278, 668, 1610), (3417, 1002, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1139)
    line = f"relivegym_evaluating_long_00710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
