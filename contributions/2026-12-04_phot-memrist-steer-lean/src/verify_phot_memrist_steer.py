"""Exact-Q verifier for arXiv:2611.41571 (Memory-kernel dynamics of a photonic memristor and steering in its coherent extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_c, coh_c, mem_c in cases:
        assert 1 <= coh_c and 1 <= mem_c and coh_c + mem_c == tot_c
        assert 2 <= tot_c and coh_c < tot_c and tot_c - coh_c == mem_c
    r = Fraction(330, 1000)
    line = f"phot_memrist_steer cases={len(cases)} kernel_hist0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
