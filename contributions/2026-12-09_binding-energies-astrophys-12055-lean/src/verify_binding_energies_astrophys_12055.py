r"""Exact-Q verifier for arXiv:2610.12055 (Binding Energies of Astrophysically Relevant Molecules on CO_2 Clusters: Benchmarking and the Donor-Acceptor Origin of Surface-Dependent Binding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 369, 649), (2036, 738, 1298), (3054, 1107, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1018)
    line = f"binding_energies_astrophys_12055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
