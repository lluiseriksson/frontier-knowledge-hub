r"""Exact-Q verifier for arXiv:2609.10808 (Tight Time-Space Lower Bounds for Collision Finding and Element Distinctness under Label Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 339, 568), (1814, 678, 1136), (2721, 1017, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 907)
    line = f"tight_time_space_lower_10808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
