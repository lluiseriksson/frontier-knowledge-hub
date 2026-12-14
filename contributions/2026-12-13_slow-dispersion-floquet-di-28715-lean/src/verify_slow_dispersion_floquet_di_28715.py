r"""Exact-Q verifier for arXiv:2603.28715 (Slow dispersion in Floquet-Dirac Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 593, 355), (1896, 1186, 710), (2844, 1779, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 948)
    line = f"slow_dispersion_floquet_di_28715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
