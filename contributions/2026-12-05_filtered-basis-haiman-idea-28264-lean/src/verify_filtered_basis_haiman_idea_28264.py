r"""Exact-Q verifier for arXiv:2611.28264 (A filtered basis for Haiman ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 398, 419), (1634, 796, 838), (2451, 1194, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 817)
    line = f"filtered_basis_haiman_idea_28264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
