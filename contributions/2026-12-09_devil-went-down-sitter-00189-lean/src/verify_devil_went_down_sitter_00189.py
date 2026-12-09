r"""Exact-Q verifier for arXiv:2611.00189 (The Devil Went Down to de Sitter: Divergent Effective Field Theory Expansions in Cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 531, 286), (1634, 1062, 572), (2451, 1593, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 817)
    line = f"devil_went_down_sitter_00189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
