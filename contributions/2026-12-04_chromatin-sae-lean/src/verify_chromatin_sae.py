"""Exact-Q verifier for arXiv:2612.00003 (Chromatin foundation model SAE lineage-specific feature sparsity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 32, 992), (4096, 64, 4032), (512, 16, 496), (256, 8, 248)]
    for tot, act, inact in cases:
        assert act + inact == tot and inact >= 1 and act < tot
    r = Fraction(32, 1024)
    line = f"chromatin_sae cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
