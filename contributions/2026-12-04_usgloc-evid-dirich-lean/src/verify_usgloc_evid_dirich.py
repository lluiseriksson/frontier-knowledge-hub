"""Exact-Q verifier for arXiv:2612.01170 (USGLoc evidential Dirichlet belief+uncertainty mass unity)."""
import hashlib
from fractions import Fraction

def main():
    evid = [4, 2, 1]
    K = len(evid)
    S = sum(evid) + K
    beliefs = [Fraction(e, S) for e in evid]
    uncert = Fraction(K, S)
    assert sum(beliefs) + uncert == Fraction(1, 1) and S == 10
    line = f"dirichlet_S={S} belief_sum={sum(beliefs)} uncertainty={uncert}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
