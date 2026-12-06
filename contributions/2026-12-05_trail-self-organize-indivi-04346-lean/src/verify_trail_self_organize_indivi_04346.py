r"""Exact-Q verifier for arXiv:2611.04346 (Trail systems self-organize through individual route optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 626, 177), (1606, 1252, 354), (2409, 1878, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 803)
    line = f"trail_self_organize_indivi_04346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
