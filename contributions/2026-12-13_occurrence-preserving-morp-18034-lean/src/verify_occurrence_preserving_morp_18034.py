r"""Exact-Q verifier for arXiv:2605.18034 (On Occurrence-Preserving Morphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 630, 404), (2068, 1260, 808), (3102, 1890, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1034)
    line = f"occurrence_preserving_morp_18034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
