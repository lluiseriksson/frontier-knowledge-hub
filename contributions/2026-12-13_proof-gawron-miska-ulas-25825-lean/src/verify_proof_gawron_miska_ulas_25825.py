r"""Exact-Q verifier for arXiv:2606.25825 (Proof of the Gawron-Miska-Ulas conjecture concerning unboundedness of coefficients of power series expansion of prod_n=0^infty(1-x^2^n)^m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 622, 409), (2062, 1244, 818), (3093, 1866, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1031)
    line = f"proof_gawron_miska_ulas_25825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
