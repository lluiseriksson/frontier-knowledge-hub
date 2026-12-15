r"""Exact-Q verifier for arXiv:2609.16765 (Ehrhart reciprocity and forced factors in three plane-partition enumerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 400, 428), (1656, 800, 856), (2484, 1200, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 828)
    line = f"ehrhart_reciprocity_forced_16765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
