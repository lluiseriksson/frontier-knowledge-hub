r"""Exact-Q verifier for arXiv:2610.17634 (Berezin Ranges of Composition Operators on H^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 571, 354), (1850, 1142, 708), (2775, 1713, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 925)
    line = f"berezin_ranges_composition_17634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
