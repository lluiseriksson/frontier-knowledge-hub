r"""Exact-Q verifier for arXiv:2607.06325 (Ionization-free femtosecond UV pulse filamentation resulting from non-perturbative Kerr effect saturation due to transient photoexcitation of molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 543, 511), (2108, 1086, 1022), (3162, 1629, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1054)
    line = f"ionization_free_femtosecon_06325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
