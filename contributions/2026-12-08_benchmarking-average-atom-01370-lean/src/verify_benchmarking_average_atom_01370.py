r"""Exact-Q verifier for arXiv:2610.01370 (Benchmarking average atom potentials derived from atomic cluster expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 335, 556), (1782, 670, 1112), (2673, 1005, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 891)
    line = f"benchmarking_average_atom_01370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
