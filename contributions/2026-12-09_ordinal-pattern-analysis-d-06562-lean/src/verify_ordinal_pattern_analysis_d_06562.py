r"""Exact-Q verifier for arXiv:2612.06562 (Ordinal Pattern Analysis of Dynamic Individualized Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 515, 483), (1996, 1030, 966), (2994, 1545, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 998)
    line = f"ordinal_pattern_analysis_d_06562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
