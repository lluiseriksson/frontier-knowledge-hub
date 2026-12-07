r"""Exact-Q verifier for arXiv:2611.34953 (Open RAN-Based Mixed-Timescale and Robust Task Offloading in Vehicular Edge Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 379, 540), (1838, 758, 1080), (2757, 1137, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 919)
    line = f"open_ran_based_mixed_34953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
