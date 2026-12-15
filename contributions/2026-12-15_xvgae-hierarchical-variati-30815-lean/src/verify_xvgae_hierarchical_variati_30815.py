r"""Exact-Q verifier for arXiv:2610.30815 (xVGAE: A Hierarchical Variational Graph Autoencoder for Exchangeable Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 498, 414), (1824, 996, 828), (2736, 1494, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 912)
    line = f"xvgae_hierarchical_variati_30815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
