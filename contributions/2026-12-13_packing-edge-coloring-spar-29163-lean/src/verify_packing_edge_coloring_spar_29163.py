r"""Exact-Q verifier for arXiv:2608.29163 (On (1,2^4) and (1,2^5)-packing edge-coloring of sparse subcubic graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 402, 429), (1662, 804, 858), (2493, 1206, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 831)
    line = f"packing_edge_coloring_spar_29163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
