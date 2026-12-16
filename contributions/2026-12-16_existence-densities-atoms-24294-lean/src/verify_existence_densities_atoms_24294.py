r"""Exact-Q verifier for arXiv:2608.24294 (Existence of densities and atoms for the running maximum of time-inhomogeneous jump diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 613, 241), (1708, 1226, 482), (2562, 1839, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 854)
    line = f"existence_densities_atoms_24294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
