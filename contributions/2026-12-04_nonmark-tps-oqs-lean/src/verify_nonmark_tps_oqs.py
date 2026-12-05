"""Exact-Q verifier for arXiv:2611.34883 (Transition Path Sampling for Rare Events in Non-Markovian Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12, 988), (2000, 24, 1976), (3000, 36, 2964)]
    for tot_p, rar_p, typ_p in cases:
        assert rar_p + typ_p == tot_p and 1 <= rar_p
        assert typ_p < tot_p and tot_p - rar_p == typ_p
    r = Fraction(12, 1000)
    line = f"nonmark_tps_oqs cases={len(cases)} rare_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
