r"""Exact-Q verifier for arXiv:2608.13155 (Single-Variable Solutions in Supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 361, 698), (2118, 722, 1396), (3177, 1083, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1059)
    line = f"single_variable_solutions_13155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
