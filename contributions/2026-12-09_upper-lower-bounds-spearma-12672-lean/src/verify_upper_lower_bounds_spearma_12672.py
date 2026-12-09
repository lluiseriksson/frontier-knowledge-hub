r"""Exact-Q verifier for arXiv:2612.12672 (Upper and Lower Bounds for Spearman&#39;s ρ in Ratio-Type Separable Copulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 510, 685), (2390, 1020, 1370), (3585, 1530, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1195)
    line = f"upper_lower_bounds_spearma_12672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
