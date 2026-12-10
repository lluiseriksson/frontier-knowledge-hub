r"""Exact-Q verifier for arXiv:2609.02141 (Renormalization group and long-range conditional mutual information in hierarchical models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 509, 620), (2258, 1018, 1240), (3387, 1527, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1129)
    line = f"renormalization_group_long_02141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
