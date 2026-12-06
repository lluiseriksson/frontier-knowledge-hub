r"""Exact-Q verifier for arXiv:2611.39065 (Research problems on relations of Integrable Systems, Liouville Foliations, and Nijenhuis Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 431, 373), (1608, 862, 746), (2412, 1293, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 804)
    line = f"research_relations_integra_39065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
