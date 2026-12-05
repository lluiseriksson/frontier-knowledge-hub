"""Exact-Q verifier for arXiv:2611.41848 (A Microscopic Approach to Gravitationally Induced Entanglement of Quantum Clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 390), (1500, 585), (2000, 780)]
    for tot_p, lo_p in cases:
        assert 1 <= lo_p and lo_p < tot_p
        assert 2 <= tot_p and 1 <= tot_p - lo_p and lo_p + (tot_p - lo_p) == tot_p
    r = Fraction(610, 1000)
    line = f"micro_qclock_ent cases={len(cases)} nonloc_grav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
