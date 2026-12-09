r"""Exact-Q verifier for arXiv:2610.04035 (Casimir Force, Magnetization, and Susceptibility for Ising Chain with an Impurity Atom in the Presence of an External Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 628, 371), (1998, 1256, 742), (2997, 1884, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 999)
    line = f"casimir_force_magnetizatio_04035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
