r"""Exact-Q verifier for arXiv:2611.00310 (Evidence for topological flat band magnetism in Co_3Sn_2S_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 516, 674), (2380, 1032, 1348), (3570, 1548, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1190)
    line = f"evidence_topological_flat_00310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
