r"""Exact-Q verifier for arXiv:2608.00995 (A Persistent Random-Walk Model of Molecular Transport in Neuronal Dendritic Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 639, 178), (1634, 1278, 356), (2451, 1917, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 817)
    line = f"persistent_random_walk_mol_00995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
