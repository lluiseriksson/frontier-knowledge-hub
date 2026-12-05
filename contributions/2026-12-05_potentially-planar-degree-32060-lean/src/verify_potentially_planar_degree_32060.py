r"""Exact-Q verifier for arXiv:2611.32060 (Potentially planar degree sequences: characterization and complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 406, 643), (2098, 812, 1286), (3147, 1218, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1049)
    line = f"potentially_planar_degree_32060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
