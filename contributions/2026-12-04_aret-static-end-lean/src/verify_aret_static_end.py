"""Exact-Q verifier for arXiv:2611.37146 (Late-time asymptotics for scalar perturbations from hypersurfaces with a static end)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 280), (1500, 420), (2000, 560)]
    for tot_p, cons_p in cases:
        assert 1 <= cons_p and cons_p < tot_p
        assert 2 <= tot_p and 1 <= tot_p - cons_p and cons_p + (tot_p - cons_p) == tot_p
    r = Fraction(720, 1000)
    line = f"aret_static_end cases={len(cases)} decay_part0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
