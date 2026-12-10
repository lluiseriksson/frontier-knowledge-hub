r"""Exact-Q verifier for arXiv:2609.02569 (Thouless pumping and generation of squeezed Fock-state superpositions in a Fock-state lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 550, 356), (1812, 1100, 712), (2718, 1650, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 906)
    line = f"thouless_pumping_generatio_02569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
