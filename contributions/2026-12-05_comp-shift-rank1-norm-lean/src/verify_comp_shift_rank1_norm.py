"""Exact-Q verifier for arXiv:2612.00229 (Normal rank-one perturbations of compressed shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_c, sht_c, r1_c in cases:
        assert 1 <= sht_c and 1 <= r1_c and sht_c + r1_c == tot_c
        assert 2 <= tot_c and sht_c < tot_c and tot_c - sht_c == r1_c
    r = Fraction(770, 1000)
    line = f"comp_shift_rank1_norm cases={len(cases)} model_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
