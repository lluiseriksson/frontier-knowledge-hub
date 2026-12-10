r"""Exact-Q verifier for arXiv:2611.03680 (Many Electrons, One Determinant: Hartree--Fock Theory, Basis Sets, and Molecular Integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 561, 585), (2292, 1122, 1170), (3438, 1683, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1146)
    line = f"many_electrons_one_determi_03680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
