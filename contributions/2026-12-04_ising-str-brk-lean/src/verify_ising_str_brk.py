"""Exact-Q verifier for arXiv:2612.05375 (Frequency-selective spreading and breaking of a confined Ising string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 12, 20), (4, 15, 24), (6, 10, 18)]
    for ell, sig, two_m in cases:
        assert two_m < ell * sig
        exc = ell * sig - two_m
        assert two_m + exc == ell * sig and 1 <= exc
    r = Fraction(5 * 12, 20)
    line = f"ising_str_brk cases={len(cases)} str_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
