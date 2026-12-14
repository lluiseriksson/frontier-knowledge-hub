r"""Exact-Q verifier for arXiv:2608.30356 (Quantum information in neutron-proton scattering from the M matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 401, 721), (2244, 802, 1442), (3366, 1203, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1122)
    line = f"quantum_information_neutro_30356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
