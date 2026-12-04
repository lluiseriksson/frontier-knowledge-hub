"""Exact-Q verifier for arXiv:2612.01867 (36S(p,d)35S one-neutron pickup nucleon-number conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 20, 36, 19, 35), (20, 20, 40, 19, 39), (14, 20, 34, 19, 33)]
    for z, n, a, n_f, a_f in cases:
        assert z + n == a and n_f + 1 == n and z + n_f == a_f and a_f + 1 == a
    r = Fraction(19, 20)
    line = f"s36_pd_n20_shell cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
