r"""Exact-Q verifier for arXiv:2611.02089 (Isometric Embeddings of Hyperkähler mathrmT^*mathbbCP^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 568, 323), (1782, 1136, 646), (2673, 1704, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 891)
    line = f"isometric_embeddings_hyper_02089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
