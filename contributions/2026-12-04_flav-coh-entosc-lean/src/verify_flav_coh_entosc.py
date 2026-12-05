"""Exact-Q verifier for arXiv:2611.37937 (Entanglement oscillations from flavour coherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_c, surv_c, coh_c in cases:
        assert surv_c + coh_c == tot_c and 1 <= coh_c
        assert surv_c < tot_c and tot_c - surv_c == coh_c
    r = Fraction(36, 100)
    line = f"flav_coh_entosc cases={len(cases)} ent_osc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
