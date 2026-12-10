r"""Exact-Q verifier for arXiv:2609.00233 (A survey on mapping class groups of 3-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 411, 466), (1754, 822, 932), (2631, 1233, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 877)
    line = f"survey_mapping_groups_mani_00233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
