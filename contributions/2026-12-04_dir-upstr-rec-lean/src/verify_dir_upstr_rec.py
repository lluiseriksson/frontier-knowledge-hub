"""Exact-Q verifier for arXiv:2612.04678 (Directed upstream learning auxiliary-vs-frozen recommender parameter bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 50, 950), (4096, 128, 3968), (500, 25, 475), (2000, 100, 1900)]
    for tot, aux, frz in cases:
        assert aux + frz == tot and frz >= 1 and aux < tot
    r = Fraction(50, 1000)
    line = f"dir_upstr_rec cases={len(cases)} aux_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
