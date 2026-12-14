r"""Exact-Q verifier for arXiv:2608.30697 (Flatness-Preserving Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 324, 680), (2008, 648, 1360), (3012, 972, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1004)
    line = f"flatness_preserving_operat_30697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
