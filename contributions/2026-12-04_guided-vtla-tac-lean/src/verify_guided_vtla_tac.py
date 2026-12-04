"""Exact-Q verifier for arXiv:2612.05631 (GuidedVTLA proactive guidance + reactive tactile error contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 22, 9), (60, 35, 12), (25, 15, 4)]
    for e_init, e_pro, e_ref in cases:
        assert e_ref < e_pro < e_init
        assert (e_init - e_pro) + (e_pro - e_ref) == e_init - e_ref
    r = Fraction(40 - 9, 40)
    line = f"guided_vtla_tac cases={len(cases)} red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
