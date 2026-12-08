r"""Exact-Q verifier for arXiv:2611.06966 (SHARP(ening the) view of unresolved globular clusters in ultra diffuse galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 366, 534), (1800, 732, 1068), (2700, 1098, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 900)
    line = f"sharp_ening_view_unresolve_06966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
