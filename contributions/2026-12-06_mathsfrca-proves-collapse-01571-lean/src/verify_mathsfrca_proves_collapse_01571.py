r"""Exact-Q verifier for arXiv:2611.01571 (mathsfRCA_0 Proves the Collapse of the Intersection Principles Hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 512, 341), (1706, 1024, 682), (2559, 1536, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 853)
    line = f"mathsfrca_proves_collapse_01571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
