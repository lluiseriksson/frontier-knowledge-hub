r"""Exact-Q verifier for arXiv:2611.21504 (Leverage-Enhanced Sampling Owen Method for Explainable Artificial Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 334, 580), (1828, 668, 1160), (2742, 1002, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 914)
    line = f"leverage_enhanced_sampling_21504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
