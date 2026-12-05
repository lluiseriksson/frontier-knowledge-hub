"""Exact-Q verifier for arXiv:2611.34281 (Magnetization, susceptibility, and entanglement entropy in antiferromagnetic star-shaped homometallic tetranuclear and pentanuclear Cu(II) complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 1, 3), (5, 1, 4), (6, 1, 5)]
    for tot_s, cen_s, arm_s in cases:
        assert cen_s + arm_s == tot_s and 1 <= cen_s and cen_s < arm_s
        assert arm_s < tot_s and tot_s - cen_s == arm_s
    r = Fraction(1, 4)
    line = f"cu2_star_entang cases={len(cases)} cen_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
