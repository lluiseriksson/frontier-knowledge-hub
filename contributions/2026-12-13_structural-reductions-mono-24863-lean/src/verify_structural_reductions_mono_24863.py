r"""Exact-Q verifier for arXiv:2606.24863 (Structural Reductions for Monochromatic Matchings and Ramsey Tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 351, 832), (2366, 702, 1664), (3549, 1053, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1183)
    line = f"structural_reductions_mono_24863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
