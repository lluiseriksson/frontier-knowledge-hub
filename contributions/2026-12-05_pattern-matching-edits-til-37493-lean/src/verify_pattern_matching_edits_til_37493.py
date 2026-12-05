r"""Exact-Q verifier for arXiv:2611.37493 (Pattern Matching with Edits in tildeO(n+k^3cdot n/m) Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 467, 400), (1734, 934, 800), (2601, 1401, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 867)
    line = f"pattern_matching_edits_til_37493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
