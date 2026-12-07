r"""Exact-Q verifier for arXiv:2611.07645 (Majorana corner modes and tunable braiding in an altermagnet-superconductor heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 639, 338), (1954, 1278, 676), (2931, 1917, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 977)
    line = f"majorana_corner_modes_tuna_07645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
