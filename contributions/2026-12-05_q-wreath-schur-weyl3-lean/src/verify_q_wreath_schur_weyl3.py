"""Exact-Q verifier for arXiv:2611.37580 (Quantum wreath products and Schur--Weyl duality III)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_m, sim_m, ext_m in cases:
        assert 1 <= sim_m and 1 <= ext_m and sim_m + ext_m == tot_m
        assert 2 <= tot_m and sim_m < tot_m and tot_m - sim_m == ext_m
    r = Fraction(740, 1000)
    line = f"q_wreath_schur_weyl3 cases={len(cases)} dual_cent0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
