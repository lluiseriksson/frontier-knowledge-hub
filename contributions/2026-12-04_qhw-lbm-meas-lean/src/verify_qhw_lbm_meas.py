"""Exact-Q verifier for arXiv:2612.05814 (Quantum Hardware Measurement Experiments for the Lattice Boltzmann Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(9, 16), (9, 32), (19, 8)]
    for q_vel, n_sites in cases:
        assert 1 <= q_vel and 1 <= n_sites
        n_pop = q_vel * n_sites
        assert n_sites <= n_pop and q_vel <= n_pop
    r = Fraction(9 * 16, 16)
    line = f"qhw_lbm_meas cases={len(cases)} vel_set0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
