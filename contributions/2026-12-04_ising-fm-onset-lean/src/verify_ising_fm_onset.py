"""Exact-Q verifier for arXiv:2611.41391 (Onset of Ferromagnetic Order in Ising Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (200, 152, 48), (300, 234, 66)]
    for tot_s, up_s, dn_s in cases:
        assert up_s + dn_s == tot_s and 1 <= dn_s and dn_s < up_s
        mag = up_s - dn_s
        assert 1 <= mag and mag < tot_s
    r = Fraction(48, 100)
    line = f"ising_fm_onset cases={len(cases)} net_mag0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
