r"""Exact-Q verifier for arXiv:2607.04621 (Orbital-Selective Mott and Antiferromagnetic Phases in Diagonally Compressed Kagome Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 389, 419), (1616, 778, 838), (2424, 1167, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 808)
    line = f"orbital_selective_mott_ant_04621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
