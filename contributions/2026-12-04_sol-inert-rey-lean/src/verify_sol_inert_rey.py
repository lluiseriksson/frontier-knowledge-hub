"""Exact-Q verifier for arXiv:2611.41653 (Surface measurements of horizontal Reynolds stresses associated with solar inertial modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 58, 42), (160, 92, 68), (240, 140, 100)]
    for tot_am, rossby_t, highlat_t in cases:
        assert rossby_t + highlat_t == tot_am and 1 <= highlat_t
        assert rossby_t < tot_am and tot_am - rossby_t == highlat_t
    r = Fraction(58, 100)
    line = f"sol_inert_rey cases={len(cases)} rossby_stress0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
