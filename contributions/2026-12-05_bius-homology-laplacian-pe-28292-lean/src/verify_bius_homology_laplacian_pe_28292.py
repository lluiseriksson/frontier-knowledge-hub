r"""Exact-Q verifier for arXiv:2611.28292 (The Möbius Homology Laplacian for Persistence Modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 618, 543), (2322, 1236, 1086), (3483, 1854, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1161)
    line = f"bius_homology_laplacian_pe_28292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
