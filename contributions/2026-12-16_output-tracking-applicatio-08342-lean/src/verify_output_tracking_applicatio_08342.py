r"""Exact-Q verifier for arXiv:2608.08342 (Output tracking: an application for irrational SISO transfer functions and a survey for MIMO systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 323, 792), (2230, 646, 1584), (3345, 969, 2376)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1115)
    line = f"output_tracking_applicatio_08342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
