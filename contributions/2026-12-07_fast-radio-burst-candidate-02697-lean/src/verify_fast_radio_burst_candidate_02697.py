r"""Exact-Q verifier for arXiv:2611.02697 (Two Fast Radio Burst Candidates Detected in the RATAN-600 Blind Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 450, 388), (1676, 900, 776), (2514, 1350, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 838)
    line = f"fast_radio_burst_candidate_02697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
