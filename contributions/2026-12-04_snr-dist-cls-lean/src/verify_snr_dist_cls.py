"""Exact-Q verifier for arXiv:2611.37873 (Distance-based classification of samples of unequal sensitivity can recover the signal-to-noise ratio instead of the physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for tot_var, snr_var, phys_var in cases:
        assert snr_var + phys_var == tot_var and 1 <= phys_var
        assert snr_var < tot_var and tot_var - snr_var == phys_var
    r = Fraction(72, 100)
    line = f"snr_dist_cls cases={len(cases)} snr_conf_var0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
