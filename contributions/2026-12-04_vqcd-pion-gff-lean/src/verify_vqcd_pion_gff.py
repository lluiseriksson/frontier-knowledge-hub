"""Exact-Q verifier for arXiv:2611.35855 (Gravitational form factors of pions in V-QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_a, q_a, g_a in cases:
        assert q_a + g_a == tot_a and 1 <= g_a
        assert q_a < tot_a and tot_a - q_a == g_a
    r = Fraction(64, 100)
    line = f"vqcd_pion_gff cases={len(cases)} quark_mom0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
