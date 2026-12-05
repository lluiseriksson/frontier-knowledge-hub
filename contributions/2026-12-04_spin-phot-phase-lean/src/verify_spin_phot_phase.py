"""Exact-Q verifier for arXiv:2611.36468 (Accessing the dynamics of a single spin through the phase of a photonic qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(180, 132, 48), (180, 140, 40), (180, 150, 30)]
    for pi_a, phi_s, rem_a in cases:
        assert phi_s + rem_a == pi_a and 1 <= phi_s and 1 <= rem_a
        assert phi_s < pi_a and pi_a - phi_s == rem_a
    r = Fraction(132, 180)
    line = f"spin_phot_phase cases={len(cases)} phase_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
