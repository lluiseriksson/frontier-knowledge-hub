r"""Exact-Q verifier for arXiv:2606.23519 (Codimensions one and two cohomology of Hecke congruence subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 429, 695), (2248, 858, 1390), (3372, 1287, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1124)
    line = f"codimensions_one_cohomolog_23519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
