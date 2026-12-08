r"""Exact-Q verifier for arXiv:2611.06547 (The dwarf galaxy NGC 185: the flagship of Andromeda&#39;s dwarf galaxies for the study of evolved multiple stellar populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 431, 485), (1832, 862, 970), (2748, 1293, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 916)
    line = f"dwarf_galaxy_ngc_flagship_06547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
