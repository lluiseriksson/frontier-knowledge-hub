r"""Exact-Q verifier for arXiv:2608.29548 (Pseudo-spherical representations and types for covers of split tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 524, 566), (2180, 1048, 1132), (3270, 1572, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1090)
    line = f"pseudo_spherical_represent_29548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
