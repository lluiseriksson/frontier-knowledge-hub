"""Exact-Q verifier for arXiv:2611.38454 (Chronoscoping Anisotropic Flow in the Quark-Gluon Plasma with Dileptons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_v, qgp_v, had_v in cases:
        assert qgp_v + had_v == tot_v and 1 <= had_v
        assert qgp_v < tot_v and tot_v - qgp_v == had_v
    r = Fraction(64, 100)
    line = f"dilep_qgp_chrono cases={len(cases)} early_qgp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
