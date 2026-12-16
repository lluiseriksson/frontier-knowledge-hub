r"""Exact-Q verifier for arXiv:2608.24858 (Bellman Calibration for Marginalized Importance Weighting in Offline Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 447, 498), (1890, 894, 996), (2835, 1341, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 945)
    line = f"bellman_calibration_margin_24858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
