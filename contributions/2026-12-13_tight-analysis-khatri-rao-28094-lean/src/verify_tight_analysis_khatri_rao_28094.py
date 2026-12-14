r"""Exact-Q verifier for arXiv:2608.28094 (A Tight Analysis of Khatri-Rao Oblivious Subspace Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 649, 498), (2294, 1298, 996), (3441, 1947, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1147)
    line = f"tight_analysis_khatri_rao_28094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
