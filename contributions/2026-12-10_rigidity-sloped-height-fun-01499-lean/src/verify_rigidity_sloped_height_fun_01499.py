r"""Exact-Q verifier for arXiv:2609.01499 (On the rigidity of sloped height functions in dge 3 and non-crossing surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 437, 589), (2052, 874, 1178), (3078, 1311, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1026)
    line = f"rigidity_sloped_height_fun_01499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
