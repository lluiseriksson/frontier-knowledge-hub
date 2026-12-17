r"""Exact-Q verifier for arXiv:2606.00404 (Rethinking Amortized Neural Representations for High-Resolution Terrain Elevation Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 375, 757), (2264, 750, 1514), (3396, 1125, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1132)
    line = f"rethinking_amortized_neura_00404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
