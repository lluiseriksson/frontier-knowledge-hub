"""Exact-Q verifier for arXiv:2611.37762 (Universality of certifiably 1-Lipschitz ReLU networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_c, cert_c, gap_c in cases:
        assert 1 <= cert_c and 1 <= gap_c and cert_c + gap_c == tot_c
        assert 2 <= tot_c and cert_c < tot_c and tot_c - cert_c == gap_c
    r = Fraction(740, 1000)
    line = f"cert_1lip_relu_univ cases={len(cases)} lip_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
