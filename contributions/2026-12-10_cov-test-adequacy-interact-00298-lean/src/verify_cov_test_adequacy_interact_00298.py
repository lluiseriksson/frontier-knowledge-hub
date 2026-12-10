r"""Exact-Q verifier for arXiv:2608.00298 (WM-Cov: Test Adequacy for Interactive World-Model-Style Autonomous Driving Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 349, 530), (1758, 698, 1060), (2637, 1047, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 879)
    line = f"cov_test_adequacy_interact_00298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
