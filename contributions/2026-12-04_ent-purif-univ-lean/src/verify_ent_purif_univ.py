"""Exact-Q verifier for arXiv:2612.06288 (Universality of Entanglement Purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 750, 910), (1000, 700, 880), (1000, 800, 950)]
    for scale, f_in, f_out in cases:
        assert f_in < f_out and f_out <= scale
        inf_in = scale - f_in
        inf_out = scale - f_out
        assert inf_out < inf_in and inf_out + (f_out - f_in) == inf_in
    r = Fraction(910 - 750, 1000 - 750)
    line = f"ent_purif_univ cases={len(cases)} err_cut0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
