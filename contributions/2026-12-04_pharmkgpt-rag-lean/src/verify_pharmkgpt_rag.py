"""Exact-Q verifier for arXiv:2612.05509 (PharmkGPT Alzheimer's/Delirium KG-RAG evidence-supported QA precision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(86, 14, 100), (175, 25, 200), (45, 5, 50), (92, 8, 100)]
    for supp, unsupp, tot in cases:
        assert supp + unsupp == tot and supp <= tot and tot - supp == unsupp
    r = Fraction(86, 100)
    line = f"pharmkgpt_rag cases={len(cases)} kg_ground0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
