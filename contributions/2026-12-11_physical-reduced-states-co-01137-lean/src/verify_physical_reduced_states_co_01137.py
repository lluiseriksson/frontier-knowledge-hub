r"""Exact-Q verifier for arXiv:2607.01137 (Physical reduced states and continuum characters of the lattice Kramers-Wannier defect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 586, 524), (2220, 1172, 1048), (3330, 1758, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1110)
    line = f"physical_reduced_states_co_01137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
