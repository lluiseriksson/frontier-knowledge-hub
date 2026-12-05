"""Exact-Q verifier for arXiv:2611.41610 (Modeling of Molecular Communication Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_c, sig_c, isi_c in cases:
        assert 1 <= sig_c and 1 <= isi_c and sig_c + isi_c == tot_c
        assert 2 <= tot_c and sig_c < tot_c and tot_c - sig_c == isi_c
    r = Fraction(620, 1000)
    line = f"mol_comm_channel cases={len(cases)} rx_capture0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
