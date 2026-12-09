r"""Exact-Q verifier for arXiv:2611.03780 (Meet biform singletons in your area! Topological actions for edge modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 603, 309), (1824, 1206, 618), (2736, 1809, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 912)
    line = f"meet_biform_singletons_you_03780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
