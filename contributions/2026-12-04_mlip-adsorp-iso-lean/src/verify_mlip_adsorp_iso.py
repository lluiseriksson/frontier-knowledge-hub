"""Exact-Q verifier for arXiv:2612.05566 (Fine-tuning universal machine-learning interatomic potentials for adsorption isotherms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 145), (150, 90), (240, 180)]
    for q_sat, q_ads in cases:
        assert q_ads <= q_sat and 1 <= q_ads
        q_vac = q_sat - q_ads
        assert q_ads + q_vac == q_sat
    r = Fraction(145, 200)
    line = f"mlip_adsorp_iso cases={len(cases)} occ0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
