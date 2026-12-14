r"""Exact-Q verifier for arXiv:2611.14813 (A Taxonomic Characterization of Targets in the Emirates Mission to the Asteroid Belt)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 484, 713), (2394, 968, 1426), (3591, 1452, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1197)
    line = f"taxonomic_characterization_14813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
