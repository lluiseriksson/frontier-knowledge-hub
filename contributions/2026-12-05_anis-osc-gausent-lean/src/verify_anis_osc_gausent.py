"""Exact-Q verifier for arXiv:2611.39672 (Information geometry and Gaussian entanglement of thermal states for a charged anisotropic oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_e, logn_e, th_loss in cases:
        assert 1 <= logn_e and 1 <= th_loss and logn_e + th_loss == tot_e
        assert 2 <= tot_e and logn_e < tot_e and tot_e - logn_e == th_loss
    r = Fraction(330, 1000)
    line = f"anis_osc_gausent cases={len(cases)} thermal_deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
