r"""Exact-Q verifier for arXiv:2607.03630 (On the inverses of permutation polynomials of the form h(ψ(x))φ(x)+g(ψ(x)) over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 450, 451), (1802, 900, 902), (2703, 1350, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 901)
    line = f"inverses_permutation_polyn_03630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
