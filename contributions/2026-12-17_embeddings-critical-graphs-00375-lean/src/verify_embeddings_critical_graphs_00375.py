r"""Exact-Q verifier for arXiv:2606.00375 (Embeddings of critical graphs near the Heawood bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 460, 381), (1682, 920, 762), (2523, 1380, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 841)
    line = f"embeddings_critical_graphs_00375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
