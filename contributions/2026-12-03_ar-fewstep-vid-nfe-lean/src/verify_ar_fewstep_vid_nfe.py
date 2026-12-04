"""Exact-Q verifier for arXiv:2612.04334 (Native autoregressive few-step video diffusion NFE)."""
import hashlib
from fractions import Fraction

def main():
    t_chunks, s_full, s_few = 16, 50, 4
    nfe_full, nfe_few = t_chunks * s_full, t_chunks * s_few
    assert nfe_few + t_chunks * (s_full - s_few) == nfe_full
    speedup = Fraction(nfe_full, nfe_few)
    assert speedup == Fraction(25, 2)
    line = f"nfe_full={nfe_full} nfe_few={nfe_few} speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
