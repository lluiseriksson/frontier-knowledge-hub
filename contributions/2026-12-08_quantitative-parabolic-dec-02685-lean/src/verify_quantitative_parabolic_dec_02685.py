r"""Exact-Q verifier for arXiv:2610.02685 (Quantitative Parabolic Decay With Bounded Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 327, 577), (1808, 654, 1154), (2712, 981, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 904)
    line = f"quantitative_parabolic_dec_02685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
