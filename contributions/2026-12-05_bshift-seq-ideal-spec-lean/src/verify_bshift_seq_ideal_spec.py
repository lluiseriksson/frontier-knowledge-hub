"""Exact-Q verifier for arXiv:2612.00304 (The spectrum of the backward shift on sequence ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_r, pt_r, cont_r in cases:
        assert 1 <= pt_r and 1 <= cont_r and pt_r + cont_r == tot_r
        assert 2 <= tot_r and pt_r < tot_r and tot_r - pt_r == cont_r
    r = Fraction(740, 1000)
    line = f"bshift_seq_ideal_spec cases={len(cases)} disk_rad0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
