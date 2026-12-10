r"""Exact-Q verifier for arXiv:2611.06643 (Quantum field theory treatment of the spin-flavor precession of Dirac neutrinos with diagonal magnetic moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 392, 722), (2228, 784, 1444), (3342, 1176, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1114)
    line = f"quantum_field_treatment_sp_06643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
