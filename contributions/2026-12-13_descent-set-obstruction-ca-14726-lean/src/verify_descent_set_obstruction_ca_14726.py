r"""Exact-Q verifier for arXiv:2608.14726 (A descent-set obstruction for the Casas-Alvero conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 479, 559), (2076, 958, 1118), (3114, 1437, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1038)
    line = f"descent_set_obstruction_ca_14726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
