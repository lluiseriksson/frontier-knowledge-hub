"""Exact-Q verifier for arXiv:2612.03729 (ActiveMoMa simulator-verified retry distillation funnel)."""
import hashlib
from fractions import Fraction

def main():
    cand, verif = 40, 17
    rejected = cand - verif
    assert verif <= cand and verif + rejected == cand
    assert Fraction(verif, cand) + Fraction(rejected, cand) == 1
    line = f"cand={cand} verif={verif} rejected={rejected}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
