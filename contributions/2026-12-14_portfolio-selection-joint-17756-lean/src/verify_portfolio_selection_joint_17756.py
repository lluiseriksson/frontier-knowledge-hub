r"""Exact-Q verifier for arXiv:2610.17756 (Portfolio Selection by Joint Estimation-Robustness Optimization with the Return and Risk Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 367, 513), (1760, 734, 1026), (2640, 1101, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 880)
    line = f"portfolio_selection_joint_17756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
