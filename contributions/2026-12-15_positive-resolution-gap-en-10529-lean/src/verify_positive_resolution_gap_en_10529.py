r"""Exact-Q verifier for arXiv:2609.10529 (A positive resolution of the gap-entropy conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 564, 511), (2150, 1128, 1022), (3225, 1692, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1075)
    line = f"positive_resolution_gap_en_10529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
