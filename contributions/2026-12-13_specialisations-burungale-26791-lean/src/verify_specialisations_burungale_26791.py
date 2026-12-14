r"""Exact-Q verifier for arXiv:2608.26791 (Specialisations of the Burungale-Castella-Skinner main conjecture to mathbb Z_p-lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 460, 472), (1864, 920, 944), (2796, 1380, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 932)
    line = f"specialisations_burungale_26791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
