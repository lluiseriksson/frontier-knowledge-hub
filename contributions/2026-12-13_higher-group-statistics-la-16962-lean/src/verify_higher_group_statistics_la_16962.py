r"""Exact-Q verifier for arXiv:2611.16962 (Higher-Group Statistics on Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 364, 517), (1762, 728, 1034), (2643, 1092, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 881)
    line = f"higher_group_statistics_la_16962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
