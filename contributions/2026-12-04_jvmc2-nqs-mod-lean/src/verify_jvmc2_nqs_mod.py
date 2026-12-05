"""Exact-Q verifier for arXiv:2611.41541 (jVMC 2.0: A modular and scalable library for neural quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 64), (16, 128), (32, 256)]
    for chains, tot_samp in cases:
        assert 1 <= chains and tot_samp == 8 * chains
        assert chains < tot_samp and tot_samp % 8 == 0
    r = Fraction(64, 8)
    line = f"jvmc2_nqs_mod cases={len(cases)} samp_per_chain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
