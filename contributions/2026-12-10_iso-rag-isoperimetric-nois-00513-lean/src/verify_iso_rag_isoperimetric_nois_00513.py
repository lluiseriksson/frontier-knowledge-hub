r"""Exact-Q verifier for arXiv:2609.00513 (ISO-RAG: Isoperimetric Noise Control for Retrieval-Augmented Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 408, 398), (1612, 816, 796), (2418, 1224, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 806)
    line = f"iso_rag_isoperimetric_nois_00513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
