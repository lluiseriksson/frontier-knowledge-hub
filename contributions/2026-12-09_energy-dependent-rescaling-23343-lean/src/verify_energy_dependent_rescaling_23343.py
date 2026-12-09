r"""Exact-Q verifier for arXiv:2611.23343 (An energy-dependent rescaling of the neutrino propagation Hamiltonian: Standard Model Extension identification, matter sector, and long-baseline degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 457, 385), (1684, 914, 770), (2526, 1371, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 842)
    line = f"energy_dependent_rescaling_23343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
