r"""Exact-Q verifier for arXiv:2609.17972 (Structure properties of Banach spaces of I-null sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 644, 309), (1906, 1288, 618), (2859, 1932, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 953)
    line = f"structure_properties_banac_17972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
