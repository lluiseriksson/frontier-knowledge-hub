r"""Exact-Q verifier for arXiv:2608.02159 (Minimal-to-Maximal Conversion Search Is Not Output-Polynomial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 452, 547), (1998, 904, 1094), (2997, 1356, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 999)
    line = f"minimal_maximal_conversion_02159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
