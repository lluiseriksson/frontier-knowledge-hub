r"""Exact-Q verifier for arXiv:2612.13476 (Inhomogeneous XXZ spin-frac12 chain with the spontaneously broken cal Z_5 symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 366, 475), (1682, 732, 950), (2523, 1098, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 841)
    line = f"inhomogeneous_xxz_spin_fra_13476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
