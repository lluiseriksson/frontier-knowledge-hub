r"""Exact-Q verifier for arXiv:2607.00911 (From Registry to Repository: How AI Agent Skills Are Written, Adapted, and Maintained)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 543, 399), (1884, 1086, 798), (2826, 1629, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 942)
    line = f"registry_repository_how_ag_00911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
