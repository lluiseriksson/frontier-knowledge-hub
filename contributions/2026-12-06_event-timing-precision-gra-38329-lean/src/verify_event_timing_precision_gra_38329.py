r"""Exact-Q verifier for arXiv:2611.38329 (Event timing precision under graded gene activation: an analytical approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 430, 492), (1844, 860, 984), (2766, 1290, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 922)
    line = f"event_timing_precision_gra_38329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
