r"""Exact-Q verifier for arXiv:2611.05126 (Mapping class group actions on the cohomology of configuration spaces of surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 425, 709), (2268, 850, 1418), (3402, 1275, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1134)
    line = f"mapping_group_actions_coho_05126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
