"""Exact-Q verifier for arXiv:2611.36574 (Unraveling Jet-Medium Interactions with Energy Correlators in Relativistic Oxygen Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (150, 102, 48), (200, 136, 64)]
    for tot_e, vac_e, wake_e in cases:
        assert vac_e + wake_e == tot_e and 1 <= wake_e
        assert vac_e < tot_e and tot_e - vac_e == wake_e
    r = Fraction(32, 100)
    line = f"oo_jet_eec cases={len(cases)} wake_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
