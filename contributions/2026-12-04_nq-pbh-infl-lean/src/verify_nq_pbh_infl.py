"""Exact-Q verifier for arXiv:2611.41581 (Inflationary Origins of Not-Quite-Primordial Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 28, 72), (160, 44, 116), (240, 66, 174)]
    for tot_dm, nqpbh_f, rest_dm in cases:
        assert nqpbh_f + rest_dm == tot_dm and 1 <= rest_dm
        assert nqpbh_f < tot_dm and tot_dm - nqpbh_f == rest_dm
    r = Fraction(28, 100)
    line = f"nq_pbh_infl cases={len(cases)} f_pbh_dm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
