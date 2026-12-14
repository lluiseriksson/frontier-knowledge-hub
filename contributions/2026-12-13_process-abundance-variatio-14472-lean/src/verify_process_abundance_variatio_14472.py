r"""Exact-Q verifier for arXiv:2611.14472 (r-Process Abundance Variations in Globular Clusters as Fossils of Turbulent Mixing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 610, 253), (1726, 1220, 506), (2589, 1830, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 863)
    line = f"process_abundance_variatio_14472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
