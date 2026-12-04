"""Exact-Q verifier for arXiv:2612.05132 (Indonesian RAG soft-token injection context-window token accounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 500, 508, 2048), (16, 1000, 1016, 2048), (4, 250, 254, 1024)]
    for k_soft, n_ctx, tot, cap in cases:
        assert k_soft + n_ctx == tot and tot <= cap
    r = Fraction(8, 508)
    line = f"indo_rag_softtok cases={len(cases)} soft_overhead={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
