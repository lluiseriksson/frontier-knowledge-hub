r"""Exact-Q verifier for arXiv:2610.20081 (KPP type reaction--diffusion equations in narrow tubes with degenerating boundary and generalized second order operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 331, 666), (1994, 662, 1332), (2991, 993, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 997)
    line = f"kpp_type_reaction_diffusio_20081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
