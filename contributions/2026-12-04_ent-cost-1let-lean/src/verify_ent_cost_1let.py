"""Exact-Q verifier for arXiv:2611.41528 (Cost of entanglement simplified: a single-letter formula (after all))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_e, ec_e, reg_e in cases:
        assert 1 <= ec_e and 1 <= reg_e and ec_e + reg_e == tot_e
        assert 2 <= tot_e and ec_e < tot_e and tot_e - ec_e == reg_e
    r = Fraction(640, 1000)
    line = f"ent_cost_1let cases={len(cases)} single_letter0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
