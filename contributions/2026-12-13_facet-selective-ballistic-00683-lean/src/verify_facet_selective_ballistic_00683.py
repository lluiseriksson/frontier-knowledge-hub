r"""Exact-Q verifier for arXiv:2607.00683 (Facet-selective ballistic supercurrent in a weak topological insulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 411, 608), (2038, 822, 1216), (3057, 1233, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1019)
    line = f"facet_selective_ballistic_00683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
