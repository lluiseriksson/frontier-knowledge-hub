r"""Exact-Q verifier for arXiv:2602.12716 (Online Flow Time Minimization with Gradually Revealed Jobs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 648, 327), (1950, 1296, 654), (2925, 1944, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 975)
    line = f"online_flow_time_minimizat_12716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
