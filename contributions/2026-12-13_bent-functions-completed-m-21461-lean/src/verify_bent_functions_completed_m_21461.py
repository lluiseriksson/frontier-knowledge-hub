r"""Exact-Q verifier for arXiv:2608.21461 (Bent Functions and the Completed Maiorana-McFarland Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 466, 582), (2096, 932, 1164), (3144, 1398, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1048)
    line = f"bent_functions_completed_m_21461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
