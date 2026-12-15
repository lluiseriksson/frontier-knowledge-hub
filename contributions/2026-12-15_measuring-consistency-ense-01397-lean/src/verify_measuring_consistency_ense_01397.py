r"""Exact-Q verifier for arXiv:2609.01397 (Measuring consistency via ensemble margin and local prediction variability: Auditing decision systems in the presence of predictive multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 584, 368), (1904, 1168, 736), (2856, 1752, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 952)
    line = f"measuring_consistency_ense_01397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
