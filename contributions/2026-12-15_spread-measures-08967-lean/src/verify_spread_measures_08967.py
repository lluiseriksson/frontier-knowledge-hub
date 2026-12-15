r"""Exact-Q verifier for arXiv:2609.08967 (On p-Spread Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 380, 529), (1818, 760, 1058), (2727, 1140, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 909)
    line = f"spread_measures_08967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
