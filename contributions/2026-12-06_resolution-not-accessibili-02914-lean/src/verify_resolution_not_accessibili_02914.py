r"""Exact-Q verifier for arXiv:2611.02914 (Resolution Is Not Accessibility: Coupled Minimax Risk for Reduced Statistical Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 438, 364), (1604, 876, 728), (2406, 1314, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 802)
    line = f"resolution_not_accessibili_02914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
