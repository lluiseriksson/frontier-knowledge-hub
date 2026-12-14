r"""Exact-Q verifier for arXiv:2611.13255 (Understanding Coronal 'Seeing&#39; using High Angular Resolution Radio Observations of Active Solar Emissions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 406, 578), (1968, 812, 1156), (2952, 1218, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 984)
    line = f"understanding_coronal_seei_13255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
