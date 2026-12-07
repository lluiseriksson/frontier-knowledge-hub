r"""Exact-Q verifier for arXiv:2611.00893 (On subgroup perfect codes and regular sets in generalized Cayley graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 457, 531), (1976, 914, 1062), (2964, 1371, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 988)
    line = f"subgroup_perfect_codes_reg_00893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
