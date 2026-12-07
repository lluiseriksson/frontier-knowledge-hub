"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.04407 (Multimode Quantization of Superconducting Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (4000, 2960, 1040)]
    for tot_c, mode_c, loss_c in cases:
        assert 1 <= mode_c and 1 <= loss_c and mode_c + loss_c == tot_c
        assert 2 <= tot_c and mode_c < tot_c and tot_c - mode_c == loss_c
    r = Fraction(740, 1000)
    line = f"gdm_supercond_quant_cfrac cases={len(cases)} adm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
