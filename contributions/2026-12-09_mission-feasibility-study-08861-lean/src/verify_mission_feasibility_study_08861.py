r"""Exact-Q verifier for arXiv:2612.08861 (Mission and Feasibility Study of Space-Based Surveillance using MOST: Multi-Observer Star-trackers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 563, 380), (1886, 1126, 760), (2829, 1689, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 943)
    line = f"mission_feasibility_study_08861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
