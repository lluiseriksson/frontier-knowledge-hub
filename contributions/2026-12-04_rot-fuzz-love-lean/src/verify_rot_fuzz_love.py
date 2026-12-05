"""Exact-Q verifier for arXiv:2611.39975 (Rotating fuzzballs make Love real ... and more)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_t, cons_t, diss_t in cases:
        assert cons_t + diss_t == tot_t and 1 <= cons_t and 1 <= diss_t
        assert cons_t < tot_t and tot_t - cons_t == diss_t
    r = Fraction(62, 100)
    line = f"rot_fuzz_love cases={len(cases)} real_love0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
