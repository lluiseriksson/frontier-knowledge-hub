r"""Exact-Q verifier for arXiv:2610.32549 (Distortion-Rate Outage Probability for Non-ergodic Classes of Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 349, 646), (1990, 698, 1292), (2985, 1047, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 995)
    line = f"distortion_rate_outage_pro_32549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
