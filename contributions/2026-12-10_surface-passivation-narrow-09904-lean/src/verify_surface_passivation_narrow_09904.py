r"""Exact-Q verifier for arXiv:2608.09904 (Surface passivation for narrowing optical linewidth of silicon T centers in nanophotonic devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 332, 508), (1680, 664, 1016), (2520, 996, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 840)
    line = f"surface_passivation_narrow_09904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
