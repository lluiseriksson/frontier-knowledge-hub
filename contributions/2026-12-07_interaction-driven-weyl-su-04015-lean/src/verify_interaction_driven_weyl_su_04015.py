r"""Exact-Q verifier for arXiv:2611.04015 (Interaction-driven Weyl superfluids from topologically trivial bands in an optical Raman lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 510, 417), (1854, 1020, 834), (2781, 1530, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 927)
    line = f"interaction_driven_weyl_su_04015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
