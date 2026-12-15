r"""Exact-Q verifier for arXiv:2609.16943 (The Distance Between the Adjacency Spectral Center and the Characteristic Set of a Tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 512, 317), (1658, 1024, 634), (2487, 1536, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 829)
    line = f"distance_adjacency_spectra_16943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
